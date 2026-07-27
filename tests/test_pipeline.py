from __future__ import annotations

from copy import deepcopy
from pathlib import Path

import pytest

from neo_core.adapters import external_tool_health
from neo_core.config import AppConfig
from neo_core.generator import generate_city
from neo_core.models import CitySpec, DesignProposal, QuarterProposal
from neo_core.ollama import OllamaPlanner
from neo_core.planning import parse_requirements
from neo_core.repair import repair_city
from neo_core.validators import (
    FINGERPRINT_WEIGHTS,
    validate_city,
    validate_identity,
    validate_traceability,
    weighted_similarity,
)

GOLDEN = Path(__file__).parent / "golden" / "seed_42.json"


def test_seed_42_matches_golden() -> None:
    assert generate_city(42).model_dump_json(indent=2) + "\n" == GOLDEN.read_text(
        encoding="utf-8"
    )


def test_city_is_valid_and_traceable() -> None:
    city = generate_city(42)
    assert validate_city(city) == []
    assert all(sector.spine_id in {"SPINE-01", "SPINE-02"} for sector in city.sectors)


def test_disconnected_sector_is_rejected() -> None:
    data = generate_city(42).model_dump()
    data["sectors"][0]["spine_id"] = "SPINE-99"
    errors = validate_traceability(CitySpec.model_validate(data))
    assert errors[0].code == "SECTOR_DISCONNECTED"


def test_duplicate_identity_is_rejected() -> None:
    data = deepcopy(generate_city(42).model_dump())
    data["sectors"][1]["identity"] = data["sectors"][0]["identity"]
    errors = validate_identity(CitySpec.model_validate(data))
    assert any(error.code == "SECTOR_DUPLICATE" for error in errors)


def test_different_seed_changes_plan() -> None:
    assert generate_city(42).model_dump() != generate_city(43).model_dump()


def test_design_proposal_changes_creative_layer_only() -> None:
    proposal = DesignProposal(
        prototype_name="Ollama Prototype",
        quarters=[
            QuarterProposal(
                name=f"Quarter {index}",
                shared_theme=f"theme {index}",
                shared_landmark=f"landmark {index}",
                shared_conflict=f"conflict {index}",
                shared_torque_concept=f"torque {index}",
                shared_particle_concept=f"Particle {index}",
            )
            for index in range(2)
        ],
    )
    city = generate_city(42, proposal)
    assert city.prototype_name == "Ollama Prototype"
    assert {quarter.shared_theme for quarter in city.quarters} == {"theme 0", "theme 1"}
    assert validate_city(city) == []


def test_requirement_parser_and_ring_generator() -> None:
    requirements = parse_requirements(
        "Generate Ring 4 with 8 sectors, 2 radial spines, torque <= 600, seed 43."
    )
    city = generate_city(requirements=requirements)
    assert requirements.model_dump() == {
        "ring_id": "R4",
        "sector_count": 8,
        "spine_count": 2,
        "torque_budget": 600.0,
        "seed": 43,
    }
    assert city.ring.sector_count == 8
    assert city.ring.spine_ids == ["SPINE-01", "SPINE-02"]


def test_weighted_similarity_and_citywide_threshold() -> None:
    city = generate_city(42)
    left = city.sectors[0].identity
    right = left.model_copy(deep=True)
    right.security_style = "different security"
    expected = 1 - FINGERPRINT_WEIGHTS["security"] / sum(FINGERPRINT_WEIGHTS.values())
    assert weighted_similarity(left, right) == pytest.approx(expected)

    data = city.model_dump()
    data["sectors"][4]["identity"] = deepcopy(data["sectors"][0]["identity"])
    data["sectors"][4]["identity"]["failure_signature"] = "different failure"
    errors = validate_identity(CitySpec.model_validate(data))
    assert any(error.code == "CITY_IDENTITY_TOO_SIMILAR" for error in errors)


def test_rotated_or_mirrored_layout_is_rejected() -> None:
    data = generate_city(42).model_dump()
    shape = data["sectors"][0]["identity"]["layout_shape"]
    data["sectors"][4]["identity"]["layout_shape"] = shape[1:] + shape[:1]
    errors = validate_identity(CitySpec.model_validate(data))
    assert any(error.code == "SECTOR_LAYOUT_DUPLICATE" for error in errors)

    data["sectors"][4]["identity"]["layout_shape"] = list(reversed(shape))
    errors = validate_identity(CitySpec.model_validate(data))
    assert any(error.code == "SECTOR_LAYOUT_DUPLICATE" for error in errors)


def test_deterministic_repair_removes_identity_errors() -> None:
    data = generate_city(42).model_dump()
    data["sectors"][1]["identity"] = deepcopy(data["sectors"][0]["identity"])
    broken = CitySpec.model_validate(data)
    first = repair_city(broken)
    second = repair_city(broken)
    assert validate_identity(first) == []
    assert first == second


def test_ollama_retries_with_solver_feedback(monkeypatch: pytest.MonkeyPatch) -> None:
    duplicate = DesignProposal(
        prototype_name="Duplicate",
        quarters=[
            QuarterProposal(
                name="Same",
                shared_theme="same",
                shared_landmark="same",
                shared_conflict="same",
                shared_torque_concept="same",
                shared_particle_concept="same",
            )
            for _ in range(2)
        ],
    )
    valid = DesignProposal(
        prototype_name="Repaired",
        quarters=[
            QuarterProposal(
                name=f"Quarter {index}",
                shared_theme=f"theme {index}",
                shared_landmark=f"landmark {index}",
                shared_conflict=f"conflict {index}",
                shared_torque_concept=f"torque {index}",
                shared_particle_concept=f"Particle {index}",
            )
            for index in range(2)
        ],
    )
    requests: list[dict] = []
    contents = [duplicate.model_dump_json(), valid.model_dump_json()]

    class Response:
        def __init__(self, content: str):
            self.content = content

        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict:
            return {"message": {"content": self.content}}

    def fake_post(*args: object, **kwargs: object) -> Response:
        requests.append(kwargs["json"])
        return Response(contents[len(requests) - 1])

    monkeypatch.setattr("neo_core.ollama.httpx.post", fake_post)
    city = OllamaPlanner(AppConfig()).plan(
        "Generate Ring 4 with 8 sectors and 2 spines.", 42
    )
    assert city.prototype_name == "Repaired"
    assert len(requests) == 2
    assert "QUARTER_IDENTITY_DUPLICATE" in requests[1]["messages"][1]["content"]


def test_ollama_falls_back_after_three_invalid_responses(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls = 0

    class Response:
        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict:
            return {"message": {"content": "invalid json"}}

    def fake_post(*args: object, **kwargs: object) -> Response:
        nonlocal calls
        calls += 1
        return Response()

    monkeypatch.setattr("neo_core.ollama.httpx.post", fake_post)
    city = OllamaPlanner(AppConfig()).plan(
        "Generate Ring 4 with 8 sectors and 2 spines.", 42
    )
    assert calls == 3
    assert validate_city(city) == []


def test_external_adapter_stubs_are_registered() -> None:
    assert {health.name for health in external_tool_health()} == {
        "Blender",
        "Unity",
        "OpenSeesPy",
        "PyChrono",
    }
