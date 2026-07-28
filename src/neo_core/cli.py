from __future__ import annotations

import argparse
import sys
from pathlib import Path

import httpx
from pydantic import BaseModel

from .adapters import external_tool_health
from .config import AppConfig
from .models import CitySpec
from .ollama import MockPlanner, OllamaPlanner
from .structural import analyze_structure
from .validators import validate_city, validate_identity


def _load(path: Path) -> CitySpec:
    return CitySpec.model_validate_json(path.read_text(encoding="utf-8"))


def _report(errors: list[object]) -> int:
    if not errors:
        print("VALID")
        return 0
    for error in errors:
        print(f"{error.code}: {error.message}")
    return 1


def _write(path: Path, model: BaseModel) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(model.model_dump_json(indent=2) + "\n", encoding="utf-8")


def doctor(config: AppConfig) -> int:
    try:
        response = httpx.get(f"{config.ollama_url}/api/tags", timeout=5)
        response.raise_for_status()
        models = [item["name"] for item in response.json().get("models", [])]
    except (httpx.HTTPError, KeyError, TypeError) as error:
        print(f"Python: OK\nOllama: ERROR ({error})")
        return 1
    selected = "OK" if config.ollama_model in models else "MISSING"
    print(f"Python: OK\nOllama: OK\nModel {config.ollama_model}: {selected}")
    for tool in external_tool_health():
        status = "AVAILABLE" if tool.available else "DEFERRED"
        print(f"{tool.name}: {status} ({tool.detail})")
    return 0 if selected == "OK" else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="neo-core")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor")

    plan = commands.add_parser("plan")
    plan.add_argument("--mock", action="store_true")
    plan.add_argument("--seed", type=int, default=42)
    plan.add_argument(
        "--prompt",
        default="Generate the canonical 8-sector Ring 4 walkable prototype.",
    )
    plan.add_argument("--output", type=Path)

    for name in ("validate", "validate-identity"):
        command = commands.add_parser(name)
        command.add_argument("path", type=Path)
    structure = commands.add_parser("analyze-structure")
    structure.add_argument("path", type=Path)
    structure.add_argument("--output", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    config = AppConfig.from_env()
    if args.command == "doctor":
        return doctor(config)
    if args.command == "plan":
        planner = MockPlanner() if args.mock else OllamaPlanner(config)
        try:
            city = planner.plan(args.prompt, args.seed)
        except (httpx.HTTPError, ValueError, KeyError) as error:
            print(f"PLANNER_ERROR: {error}")
            return 1
        errors = validate_city(city)
        if errors:
            return _report(errors)
        output = args.output or config.output_dir / "city_spec.json"
        _write(output, city)
        print(output)
        return 0

    city = _load(args.path)
    if args.command == "analyze-structure":
        errors = validate_city(city)
        if errors:
            return _report(errors)
        output = args.output or config.output_dir / "structural_analysis.json"
        _write(output, analyze_structure(city))
        print(output)
        return 0
    if args.command == "validate-identity":
        return _report(validate_identity(city))
    return _report(validate_city(city))


if __name__ == "__main__":
    sys.exit(main())
