from __future__ import annotations

from dataclasses import dataclass

import networkx as nx

from .models import CitySpec, SectorIdentity

FINGERPRINT_WEIGHTS = {
    "district_family": 2.0,
    "topology": 2.0,
    "layout_shape": 2.0,
    "vertical_profile": 1.0,
    "landmark": 1.5,
    "mechanical_signature": 1.5,
    "particle_signature": 1.0,
    "hazard": 1.0,
    "security": 0.75,
    "traversal": 1.5,
    "failure": 1.5,
}


@dataclass(frozen=True)
class ValidationError:
    code: str
    message: str


def canonical_layout(shape: list[int]) -> tuple[int, ...]:
    sequence = tuple(shape)
    reversed_sequence = tuple(reversed(sequence))
    variants = [
        candidate[index:] + candidate[:index]
        for candidate in (sequence, reversed_sequence)
        for index in range(len(candidate))
    ]
    return min(variants)


def weighted_similarity(left: SectorIdentity, right: SectorIdentity) -> float:
    first = left.fingerprint()
    second = right.fingerprint()
    intersection = sum(
        weight
        for key, weight in FINGERPRINT_WEIGHTS.items()
        if (
            canonical_layout(first[key]) == canonical_layout(second[key])
            if key == "layout_shape"
            else first[key] == second[key]
        )
    )
    return intersection / sum(FINGERPRINT_WEIGHTS.values())


def validate_identity(city: CitySpec) -> list[ValidationError]:
    errors: list[ValidationError] = []
    by_id = {sector.id: sector for sector in city.sectors}

    for quarter in city.quarters:
        members = [by_id[sector_id] for sector_id in quarter.sector_ids if sector_id in by_id]
        if len(members) != 4:
            errors.append(ValidationError("QUARTER_MEMBERS_INVALID", quarter.id))
            continue
        if {sector.identity.district_family for sector in members} != set(
            ["Machinist Guild", "Press Ring", "Brass Bazaar", "Citizen Slumber"]
        ):
            errors.append(ValidationError("QUARTER_DISTRICTS_INVALID", quarter.id))
        for index, left in enumerate(members):
            for right in members[index + 1 :]:
                similarity = weighted_similarity(left.identity, right.identity)
                if similarity >= quarter.identity_similarity_limit:
                    errors.append(
                        ValidationError(
                            "SECTOR_IDENTITY_TOO_SIMILAR",
                            f"{left.id}/{right.id}: {similarity:.2f}",
                        )
                    )

    for index, left in enumerate(city.quarters):
        left_fingerprint = (
            left.shared_theme,
            left.shared_landmark,
            left.shared_conflict,
            left.shared_torque_concept,
            left.shared_particle_concept,
        )
        for right in city.quarters[index + 1 :]:
            right_fingerprint = (
                right.shared_theme,
                right.shared_landmark,
                right.shared_conflict,
                right.shared_torque_concept,
                right.shared_particle_concept,
            )
            if left_fingerprint == right_fingerprint:
                errors.append(
                    ValidationError("QUARTER_IDENTITY_DUPLICATE", f"{left.id}/{right.id}")
                )

    for index, left in enumerate(city.sectors):
        right = city.sectors[(index + 1) % len(city.sectors)]
        similarity = weighted_similarity(left.identity, right.identity)
        if similarity >= 0.65:
            errors.append(
                ValidationError(
                    "NEIGHBOR_IDENTITY_TOO_SIMILAR",
                    f"{left.id}/{right.id}: {similarity:.2f}",
                )
            )

    for index, left in enumerate(city.sectors):
        for right in city.sectors[index + 1 :]:
            similarity = weighted_similarity(left.identity, right.identity)
            if similarity >= 0.80:
                errors.append(
                    ValidationError(
                        "CITY_IDENTITY_TOO_SIMILAR",
                        f"{left.id}/{right.id}: {similarity:.2f}",
                    )
                )
            if left.identity.fingerprint() == right.identity.fingerprint():
                errors.append(ValidationError("SECTOR_DUPLICATE", f"{left.id}/{right.id}"))
            if canonical_layout(left.identity.layout_shape) == canonical_layout(
                right.identity.layout_shape
            ):
                errors.append(
                    ValidationError(
                        "SECTOR_LAYOUT_DUPLICATE",
                        f"{left.id}/{right.id}",
                    )
                )
    return errors


def validate_traceability(city: CitySpec) -> list[ValidationError]:
    graph = nx.DiGraph()
    graph.add_node(city.core_id)
    for spine in city.spines:
        graph.add_edge(spine.core_id, spine.id)
    for sector in city.sectors:
        graph.add_edge(sector.spine_id, sector.clock_cell.id)
        graph.add_edge(sector.clock_cell.id, sector.id)

    errors: list[ValidationError] = []
    spine_ids = {spine.id for spine in city.spines}
    for sector in city.sectors:
        if sector.spine_id not in spine_ids or not nx.has_path(graph, city.core_id, sector.id):
            errors.append(ValidationError("SECTOR_DISCONNECTED", sector.id))
    return errors


def validate_city(city: CitySpec) -> list[ValidationError]:
    errors = validate_traceability(city)
    errors.extend(validate_identity(city))
    if sum(spine.torque_capacity for spine in city.spines) > 600:
        errors.append(ValidationError("TORQUE_BUDGET_EXCEEDED", "Ring 4 prototype > 600"))
    return errors
