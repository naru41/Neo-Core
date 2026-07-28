from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

import httpx
import pytest
from pydantic import ValidationError as PydanticValidationError

from neo_core.adapters import external_tool_health
from neo_core.config import AppConfig
from neo_core.generator import generate_city
from neo_core.models import CitySpec, ClockCell, DesignProposal, QuarterProposal
from neo_core.ollama import OllamaPlanner
from neo_core.planning import parse_requirements
from neo_core.repair import repair_city
from neo_core.validators import (
    FINGERPRINT_WEIGHTS,
    categorical_distance,
    graph_similarity,
    landmark_similarity,
    layout_shape_similarity,
    sector_difference_count,
    tag_set_similarity,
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
    with pytest.raises(PydanticValidationError, match="unknown spine"):
        CitySpec.model_validate(data)


def test_duplicate_identity_is_rejected() -> None:
    data = deepcopy(generate_city(42).model_dump())
    target = data["sectors"][1]["identity"]
    duplicate = deepcopy(data["sectors"][0]["identity"])
    duplicate["identity_id"] = target["identity_id"]
    duplicate["identity_seed"] = target["identity_seed"]
    data["sectors"][1]["identity"] = duplicate
    errors = validate_identity(CitySpec.model_validate(data))
    assert any(error.code == "SECTOR_DUPLICATE" for error in errors)


def test_different_seed_changes_plan() -> None:
    first = generate_city(42)
    second = generate_city(43)
    assert first.model_dump() != second.model_dump()
    assert len({sector.identity.identity_seed for sector in first.sectors}) == 8
    assert all(
        sum(
            left.identity.model_dump()[key] != right.identity.model_dump()[key]
            for key in type(left.identity).model_fields
        )
        >= 10
        for left, right in zip(first.sectors, second.sectors)
    )


def test_design_proposal_changes_creative_layer_only() -> None:
    proposal = DesignProposal(
        prototype_name="Ollama Prototype",
        quarters=[
            QuarterProposal(
                name=f"Q{index}",
                shared_theme=f"theme {index}",
                shared_landmark=f"L{index}",
                shared_conflict=f"C{index}",
                shared_torque_concept=f"torque {index}",
                shared_particle_concept=f"P{index}",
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
    assert weighted_similarity(left, right) == pytest.approx(1 - 0.55 * (1 - expected))

    data = city.model_dump()
    target = data["sectors"][4]["identity"]
    duplicate = deepcopy(data["sectors"][0]["identity"])
    duplicate["identity_id"] = target["identity_id"]
    duplicate["identity_seed"] = target["identity_seed"]
    duplicate["failure_signature"] = "different failure"
    data["sectors"][4]["identity"] = duplicate
    errors = validate_identity(CitySpec.model_validate(data))
    assert any(error.code == "SECTOR_IDENTITY_TOO_SIMILAR" for error in errors)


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
    target = data["sectors"][1]["identity"]
    duplicate = deepcopy(data["sectors"][0]["identity"])
    duplicate["identity_id"] = target["identity_id"]
    duplicate["identity_seed"] = target["identity_seed"]
    data["sectors"][1]["identity"] = duplicate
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
                name=f"Q{index}",
                shared_theme=f"T{index}",
                shared_landmark=f"L{index}",
                shared_conflict=f"C{index}",
                shared_torque_concept=f"R{index}",
                shared_particle_concept=f"P{index}",
            )
            for index in range(2)
        ],
    )
    requests: list[dict] = []
    contents = [
        json.dumps(
            {
                "p": proposal.prototype_name,
                "q": [list(quarter.model_dump().values()) for quarter in proposal.quarters],
            }
        )
        for proposal in (duplicate, valid)
    ]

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
    assert requests[0]["think"] is False
    assert set(requests[0]["format"]["properties"]) == {"p", "q"}
    assert requests[0]["options"]["num_ctx"] == 2048
    assert requests[0]["options"]["num_predict"] == 64
    assert "QUARTER_IDENTITY_TOO_SIMILAR" in requests[1]["messages"][1]["content"]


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


def test_ollama_falls_back_immediately_after_timeout(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls = 0

    def fake_post(*args: object, **kwargs: object) -> object:
        nonlocal calls
        calls += 1
        raise httpx.ReadTimeout("slow local model")

    monkeypatch.setattr("neo_core.ollama.httpx.post", fake_post)
    city = OllamaPlanner(AppConfig()).plan(
        "Generate Ring 4 with 8 sectors and 2 spines.", 42
    )
    assert calls == 1
    assert validate_city(city) == []


def test_external_adapter_stubs_are_registered() -> None:
    assert {health.name for health in external_tool_health()} == {
        "Blender",
        "Unity",
        "OpenSeesPy",
        "PyChrono",
    }


def test_units_and_clock_cell_schema_are_complete() -> None:
    city = generate_city(42)
    assert city.units.torque == "newton_meter"
    required = {
        "structural_platform",
        "torque_input",
        "torque_output",
        "torque_junction",
        "particle_input",
        "particle_output",
        "particle_junction",
        "locking_clutch",
        "maintenance_route",
        "public_route",
        "emergency_route",
        "damage_boundary",
        "dependency_list",
        "construction_sequence",
        "repair_clearance",
    }
    assert required <= set(ClockCell.model_fields)


def test_id_format_uniqueness_and_references_are_enforced() -> None:
    data = generate_city(42).model_dump()
    data["sectors"][0]["id"] = "BROKEN"
    with pytest.raises(PydanticValidationError):
        CitySpec.model_validate(data)

    data = generate_city(42).model_dump()
    data["sectors"][1]["clock_cell"]["id"] = data["sectors"][0]["clock_cell"]["id"]
    with pytest.raises(PydanticValidationError, match="Clock Cell IDs must be unique"):
        CitySpec.model_validate(data)

    data = generate_city(42).model_dump()
    data["ring"]["spine_ids"] = ["SPINE-01", "SPINE-01"]
    with pytest.raises(PydanticValidationError, match="Ring spine IDs"):
        CitySpec.model_validate(data)

    data = generate_city(42).model_dump()
    data["ring"]["sector_count"] = 7
    with pytest.raises(PydanticValidationError, match="Ring sector count"):
        CitySpec.model_validate(data)

    data = generate_city(42).model_dump()
    data["quarters"][0]["identity_similarity_limit"] = 0.99
    with pytest.raises(PydanticValidationError):
        CitySpec.model_validate(data)


def test_dimension_minimums_are_enforced() -> None:
    data = generate_city(42).model_dump()
    source = deepcopy(data["sectors"][3]["identity"])
    target = data["sectors"][4]["identity"]
    source["identity_id"] = target["identity_id"]
    source["identity_seed"] = target["identity_seed"]
    source["district_family"] = target["district_family"]
    source["street_topology"] = "audit unique topology"
    source["layout_shape"] = [97, 101, 103, 109]
    source["vertical_profile"] = "audit unique vertical profile"
    data["sectors"][4]["identity"] = source
    city = CitySpec.model_validate(data)
    assert sector_difference_count(
        city.sectors[3].identity,
        city.sectors[4].identity,
    ) == 3
    errors = validate_identity(city)
    assert any(
        error.code == "SECTOR_IDENTITY_TOO_SIMILAR" and "3/5 dimensions" in error.message
        for error in errors
    )

    data = generate_city(42).model_dump()
    source = deepcopy(data["sectors"][0]["identity"])
    target = data["sectors"][1]["identity"]
    source["identity_id"] = target["identity_id"]
    source["identity_seed"] = target["identity_seed"]
    source["district_family"] = target["district_family"]
    source["primary_landmark"] = "audit landmark"
    source["street_topology"] = "audit topology"
    source["layout_shape"] = [41, 43, 47, 53]
    source["vertical_profile"] = "audit vertical profile"
    source["mechanical_signature"] = "audit mechanism"
    source["torque_behavior"] = "audit torque"
    source["particle_signature"] = "audit Particle behavior"
    data["sectors"][1]["identity"] = source
    city = CitySpec.model_validate(data)
    assert sector_difference_count(
        city.sectors[0].identity,
        city.sectors[1].identity,
    ) == 7
    errors = validate_identity(city)
    assert any(
        error.code == "SECTOR_IDENTITY_TOO_SIMILAR" and "7/8 dimensions" in error.message
        for error in errors
    )

    data = generate_city(42).model_dump()
    first = data["quarters"][0]
    second = data["quarters"][1]
    for key in generate_city(42).quarters[0].fingerprint():
        second[key] = deepcopy(first[key])
    second["shared_theme"] += " one difference"
    errors = validate_identity(CitySpec.model_validate(data))
    assert any(error.code == "QUARTER_IDENTITY_TOO_SIMILAR" for error in errors)


def test_rotated_or_mirrored_quarter_layout_is_rejected() -> None:
    data = generate_city(42).model_dump()
    shape = data["quarters"][0]["layout_shape"]
    data["quarters"][1]["layout_shape"] = shape[1:] + shape[:1]
    errors = validate_identity(CitySpec.model_validate(data))
    assert any(error.code == "QUARTER_LAYOUT_DUPLICATE" for error in errors)

    data["quarters"][1]["layout_shape"] = list(reversed(shape))
    errors = validate_identity(CitySpec.model_validate(data))
    assert any(error.code == "QUARTER_LAYOUT_DUPLICATE" for error in errors)


def test_all_similarity_components_are_active() -> None:
    left = generate_city(42).sectors[0].identity
    right = left.model_copy(deep=True)
    assert categorical_distance(left, right) == 0
    assert tag_set_similarity(left, right) == 1
    assert graph_similarity(left.street_graph, right.street_graph) == 1
    assert landmark_similarity(left, right) == 1
    assert layout_shape_similarity(left.layout_shape, right.layout_shape) == 1

    right.tags = ["different", "tag", "set"]
    right.primary_landmark = "unrelated beacon"
    right.landmark_tags = ["unrelated", "beacon"]
    assert tag_set_similarity(left, right) == 0
    assert landmark_similarity(left, right) == 0


def test_qwen_36_27b_is_the_default_model() -> None:
    config = AppConfig()
    assert config.ollama_model == "qwen3.6:27b"
    assert config.ollama_timeout == 240
