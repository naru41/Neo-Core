from __future__ import annotations

import json
from typing import Annotated, Protocol

import httpx
from pydantic import BaseModel, ConfigDict, Field, StringConstraints

from .config import AppConfig
from .generator import generate_city
from .models import CitySpec, DesignProposal, QuarterProposal
from .planning import parse_requirements
from .repair import repair_city
from .validators import validate_city

SYSTEM_PROMPT = """You are the local creative design brain for Neo-Core.
Return JSON only in this exact shape:
{"p":"...", "q":[
 ["name","theme","landmark","conflict","torque","particle"],
 ["name","theme","landmark","conflict","torque","particle"]]}
Each string must contain one short word. Do not add markdown or other fields.
Canon: Grand Drive is a seven-ring clock city powered by the finite Eternal
Mechanism. Ring 4 is The Bourgeois Axle, rotates counter-clockwise, and each
four-sector Quarter contains Machinist Guild, Press Ring, Brass Bazaar, and
Citizen Slumber. Every sector must trace through a Clock Cell and Radial Spine
to CORE-001. Every sector and Quarter must have a unique identity and failure.
Propose exactly two distinct Quarter concepts. Do not generate sectors,
topology, IDs, capacities, or routes; deterministic code owns those.
You propose; deterministic validators decide whether the result is valid."""

ShortText = Annotated[str, StringConstraints(min_length=1, max_length=8)]


class CompactProposal(BaseModel):
    model_config = ConfigDict(extra="forbid")

    p: Annotated[str, StringConstraints(min_length=1, max_length=12)]
    q: list[tuple[ShortText, ShortText, ShortText, ShortText, ShortText, ShortText]] = (
        Field(min_length=2, max_length=2)
    )


class Planner(Protocol):
    def plan(self, prompt: str, seed: int) -> CitySpec: ...


class MockPlanner:
    def plan(self, prompt: str, seed: int) -> CitySpec:
        requirements = parse_requirements(prompt, seed)
        return generate_city(requirements=requirements)


class OllamaPlanner:
    def __init__(self, config: AppConfig):
        self.config = config

    def plan(self, prompt: str, seed: int) -> CitySpec:
        requirements = parse_requirements(prompt, seed)
        feedback = ""
        for _ in range(3):
            try:
                response = httpx.post(
                    f"{self.config.ollama_url}/api/chat",
                    json={
                        "model": self.config.ollama_model,
                        "stream": False,
                        "think": False,
                        "format": CompactProposal.model_json_schema(),
                        "options": {
                            "seed": requirements.seed,
                            "temperature": 0.4,
                            "num_ctx": 2048,
                            "num_predict": 64,
                        },
                        "messages": [
                            {"role": "system", "content": SYSTEM_PROMPT},
                            {"role": "user", "content": prompt + feedback},
                        ],
                    },
                    timeout=self.config.ollama_timeout,
                )
                response.raise_for_status()
                content = response.json()["message"]["content"]
                compact = CompactProposal.model_validate(json.loads(content))
                fields = tuple(QuarterProposal.model_fields)
                proposal = DesignProposal(
                    prototype_name=compact.p,
                    quarters=[
                        QuarterProposal.model_validate(dict(zip(fields, values, strict=True)))
                        for values in compact.q
                    ],
                )
                city = generate_city(proposal=proposal, requirements=requirements)
                errors = validate_city(city)
                if not errors:
                    return city
                feedback = "\nRepair these solver errors: " + "; ".join(
                    f"{error.code}: {error.message}" for error in errors
                )
            except httpx.TimeoutException:
                break
            except (httpx.HTTPError, ValueError, KeyError) as error:
                feedback = f"\nPrevious JSON was invalid. Repair it: {error}"
        return repair_city(generate_city(requirements=requirements))
