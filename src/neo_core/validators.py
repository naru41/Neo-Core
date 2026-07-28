from __future__ import annotations

from dataclasses import dataclass
from math import isclose, pi

import networkx as nx

from .models import CitySpec, GraphSignature, Quarter, SectorIdentity

FINGERPRINT_WEIGHTS = {
    "district_family": 2.0,
    "topology": 2.0,
    "vertical_profile": 1.0,
    "landmark": 1.5,
    "mechanical_signature": 1.5,
    "torque_behavior": 1.0,
    "particle_signature": 1.0,
    "hazard": 1.0,
    "security": 0.75,
    "traversal": 1.5,
    "combat": 1.0,
    "stealth": 1.0,
    "sound": 0.75,
    "lighting": 0.75,
    "palette": 0.75,
    "social": 0.75,
    "history": 0.75,
    "failure": 1.5,
    "loot": 0.75,
    "movement_window": 1.0,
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


def _jaccard(left: set[object], right: set[object]) -> float:
    union = left | right
    return len(left & right) / len(union) if union else 1.0


def categorical_similarity(left: SectorIdentity, right: SectorIdentity) -> float:
    first = left.fingerprint()
    second = right.fingerprint()
    intersection = sum(
        weight
        for key, weight in FINGERPRINT_WEIGHTS.items()
        if first[key] == second[key]
    )
    return intersection / sum(FINGERPRINT_WEIGHTS.values())


def categorical_distance(left: SectorIdentity, right: SectorIdentity) -> float:
    return 1.0 - categorical_similarity(left, right)


def tag_set_similarity(left: SectorIdentity, right: SectorIdentity) -> float:
    return _jaccard(set(left.tags), set(right.tags))


def graph_similarity(
    left: GraphSignature,
    right: GraphSignature,
    *,
    directed: bool = False,
) -> float:
    graph_type = nx.DiGraph if directed else nx.Graph
    first = graph_type()
    second = graph_type()
    first.add_nodes_from(left.nodes)
    first.add_edges_from(left.edges)
    second.add_nodes_from(right.nodes)
    second.add_edges_from(right.edges)
    if nx.is_isomorphic(first, second):
        return 1.0
    first_degrees = {(degree, index) for index, degree in enumerate(sorted(dict(first.degree()).values()))}
    second_degrees = {
        (degree, index) for index, degree in enumerate(sorted(dict(second.degree()).values()))
    }
    return _jaccard(first_degrees, second_degrees)


def landmark_similarity(left: SectorIdentity, right: SectorIdentity) -> float:
    words = _jaccard(
        set(left.primary_landmark.lower().split()),
        set(right.primary_landmark.lower().split()),
    )
    tags = _jaccard(set(left.landmark_tags), set(right.landmark_tags))
    return (words + tags) / 2


def layout_shape_similarity(left: list[int], right: list[int]) -> float:
    if canonical_layout(left) == canonical_layout(right):
        return 1.0
    return _jaccard(set(enumerate(canonical_layout(left))), set(enumerate(canonical_layout(right))))


def weighted_similarity(left: SectorIdentity, right: SectorIdentity) -> float:
    return (
        0.55 * categorical_similarity(left, right)
        + 0.10 * tag_set_similarity(left, right)
        + 0.10 * graph_similarity(left.street_graph, right.street_graph)
        + 0.10
        * graph_similarity(left.traversal_graph, right.traversal_graph, directed=True)
        + 0.10 * landmark_similarity(left, right)
        + 0.05 * layout_shape_similarity(left.layout_shape, right.layout_shape)
    )


def sector_difference_count(left: SectorIdentity, right: SectorIdentity) -> int:
    dimensions = [
        (left.district_family, right.district_family),
        (left.primary_landmark, right.primary_landmark),
        (
            (left.street_topology, canonical_layout(left.layout_shape)),
            (right.street_topology, canonical_layout(right.layout_shape)),
        ),
        (left.vertical_profile, right.vertical_profile),
        (left.mechanical_signature, right.mechanical_signature),
        (left.torque_behavior, right.torque_behavior),
        (left.particle_signature, right.particle_signature),
        (left.primary_gameplay_route, right.primary_gameplay_route),
        (left.combat_signature, right.combat_signature),
        (left.stealth_signature, right.stealth_signature),
        (left.security_style, right.security_style),
        (left.local_hazard, right.local_hazard),
        (left.sound_signature, right.sound_signature),
        (left.lighting_signature, right.lighting_signature),
        (left.color_material_palette, right.color_material_palette),
        (left.public_activity, right.public_activity),
        (left.historical_origin, right.historical_origin),
        (left.failure_signature, right.failure_signature),
        (left.loot_signature, right.loot_signature),
        (left.movement_window_opportunity, right.movement_window_opportunity),
    ]
    return sum(first != second for first, second in dimensions)


def quarter_difference_count(left: Quarter, right: Quarter) -> int:
    first = left.fingerprint()
    second = right.fingerprint()
    return sum(first[key] != second[key] for key in first)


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
                differences = sector_difference_count(left.identity, right.identity)
                if differences < 8:
                    errors.append(
                        ValidationError(
                            "SECTOR_IDENTITY_TOO_SIMILAR",
                            f"same-quarter {left.id}/{right.id}: {differences}/8 dimensions",
                        )
                    )
                if similarity >= quarter.identity_similarity_limit:
                    errors.append(
                        ValidationError(
                            "SECTOR_IDENTITY_TOO_SIMILAR",
                            f"{left.id}/{right.id}: {similarity:.2f}",
                        )
                    )

    for index, left in enumerate(city.quarters):
        for right in city.quarters[index + 1 :]:
            differences = quarter_difference_count(left, right)
            if differences < 10:
                errors.append(
                    ValidationError(
                        "QUARTER_IDENTITY_TOO_SIMILAR",
                        f"{left.id}/{right.id}: {differences}/10 dimensions",
                    )
                )
            if canonical_layout(left.layout_shape) == canonical_layout(right.layout_shape):
                errors.append(
                    ValidationError(
                        "QUARTER_LAYOUT_DUPLICATE",
                        f"{left.id}/{right.id}",
                    )
                )

    for index, left in enumerate(city.sectors):
        right = city.sectors[(index + 1) % len(city.sectors)]
        similarity = weighted_similarity(left.identity, right.identity)
        differences = sector_difference_count(left.identity, right.identity)
        if differences < 5:
            errors.append(
                ValidationError(
                    "SECTOR_IDENTITY_TOO_SIMILAR",
                    f"neighbor {left.id}/{right.id}: {differences}/5 dimensions",
                )
            )
        if similarity >= 0.65:
            errors.append(
                ValidationError(
                    "SECTOR_IDENTITY_TOO_SIMILAR",
                    f"{left.id}/{right.id}: {similarity:.2f}",
                )
            )

    for index, left in enumerate(city.sectors):
        for right in city.sectors[index + 1 :]:
            similarity = weighted_similarity(left.identity, right.identity)
            if similarity >= 0.80:
                errors.append(
                    ValidationError(
                        "SECTOR_IDENTITY_TOO_SIMILAR",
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
            if graph_similarity(left.identity.street_graph, right.identity.street_graph) == 1:
                errors.append(
                    ValidationError("SECTOR_STREET_GRAPH_DUPLICATE", f"{left.id}/{right.id}")
                )
            if (
                graph_similarity(
                    left.identity.traversal_graph,
                    right.identity.traversal_graph,
                    directed=True,
                )
                == 1
            ):
                errors.append(
                    ValidationError(
                        "SECTOR_TRAVERSAL_GRAPH_DUPLICATE",
                        f"{left.id}/{right.id}",
                    )
                )
            if (
                left.identity.lighting_signature == right.identity.lighting_signature
                and left.identity.sound_signature == right.identity.sound_signature
            ):
                errors.append(
                    ValidationError("SECTOR_AUDIO_VISUAL_DUPLICATE", f"{left.id}/{right.id}")
                )
            if left.identity.failure_signature == right.identity.failure_signature:
                errors.append(
                    ValidationError("SECTOR_FAILURE_DUPLICATE", f"{left.id}/{right.id}")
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


def validate_engineering(city: CitySpec) -> list[ValidationError]:
    errors: list[ValidationError] = []
    sectors = {sector.id: sector for sector in city.sectors}

    for flow in (city.torque_graph, city.particle_graph):
        graph = nx.DiGraph(
            (edge.source, edge.target)
            for edge in flow.edges
            if not edge.backup
        )
        for edge in flow.edges:
            if edge.load > edge.capacity:
                errors.append(
                    ValidationError(
                        "FLOW_CAPACITY_EXCEEDED",
                        f"{flow.kind} {edge.source}/{edge.target}: "
                        f"{edge.load:.2f}/{edge.capacity:.2f}",
                    )
                )
        for node in flow.nodes:
            incoming = [edge for edge in flow.edges if edge.target == node]
            outgoing = [edge for edge in flow.edges if edge.source == node]
            if (
                incoming
                and outgoing
                and not isclose(
                    sum(edge.load for edge in incoming),
                    sum(edge.load for edge in outgoing),
                )
            ):
                errors.append(
                    ValidationError(
                        "FLOW_CONSERVATION_ERROR",
                        f"{flow.kind} {node}",
                    )
                )
        for sector in city.sectors:
            if not nx.has_path(graph, city.core_id, sector.id):
                errors.append(
                    ValidationError(
                        "FLOW_RECEIVER_DISCONNECTED",
                        f"{flow.kind} {sector.id}",
                    )
                )
            backups = [
                edge
                for edge in flow.edges
                if edge.target == sector.clock_cell.id
                and edge.backup
                and edge.source != sector.spine_id
            ]
            if not backups:
                errors.append(
                    ValidationError(
                        "BACKUP_ROUTE_MISSING",
                        f"{flow.kind} {sector.id}",
                    )
                )
            primary_load = max(
                (
                    edge.load
                    for edge in flow.edges
                    if edge.target == sector.clock_cell.id and not edge.backup
                ),
                default=0,
            )
            if any(edge.capacity < primary_load for edge in backups):
                errors.append(
                    ValidationError(
                        "BACKUP_CAPACITY_INSUFFICIENT",
                        f"{flow.kind} {sector.id}",
                    )
                )
        for failed_spine in city.spines:
            for alternate_spine in city.spines:
                if alternate_spine.id == failed_spine.id:
                    continue
                upstream = next(
                    (
                        edge
                        for edge in flow.edges
                        if edge.source == city.core_id
                        and edge.target == alternate_spine.id
                    ),
                    None,
                )
                normal_load = sum(
                    edge.load
                    for edge in flow.edges
                    if edge.source == alternate_spine.id and not edge.backup
                )
                failover_load = sum(
                    primary.load
                    for primary in flow.edges
                    if primary.source == failed_spine.id
                    and not primary.backup
                    and any(
                        backup.target == primary.target
                        and backup.source == alternate_spine.id
                        and backup.backup
                        for backup in flow.edges
                    )
                )
                if (
                    upstream is None
                    or normal_load + failover_load > upstream.capacity
                ):
                    errors.append(
                        ValidationError(
                            "BACKUP_SOURCE_CAPACITY_INSUFFICIENT",
                            f"{flow.kind} {failed_spine.id}/{alternate_spine.id}",
                        )
                    )

    dependency = nx.DiGraph(city.dependency_graph.edges)
    for sector in city.sectors:
        for target in (sector.id, sector.clock_cell.emergency_route):
            if not nx.has_path(dependency, city.core_id, target):
                errors.append(
                    ValidationError(
                        "DEPENDENCY_PATH_MISSING",
                        f"{sector.id}/{target}",
                    )
                )

    placements = sorted(
        city.movement_schedule.placements,
        key=lambda placement: placement.angle_start,
    )
    if (
        [placement.angle_start for placement in placements]
        != [index * 45 for index in range(8)]
        or [placement.angle_end for placement in placements]
        != [(index + 1) * 45 for index in range(8)]
    ):
        errors.append(
            ValidationError(
                "PLACEMENT_COLLISION",
                "Ring 4 sector angles must partition 360 degrees",
            )
        )
    for placement in placements:
        arc_width = (
            placement.inner_radius
            * (placement.angle_end - placement.angle_start)
            * pi
            / 180
        )
        radial_width = placement.outer_radius - placement.inner_radius
        if placement.collision_clearance * 2 >= min(arc_width, radial_width):
            errors.append(
                ValidationError(
                    "PLACEMENT_COLLISION",
                    f"{placement.sector_id} collision clearance exceeds available space",
                )
            )

    windows = city.movement_schedule.windows
    offsets = sorted(window.movement_offset_seconds for window in windows)
    repeat_seconds = city.movement_schedule.repeat_minutes * 60
    gaps = [
        right - left
        for left, right in zip(offsets, offsets[1:])
    ] + [offsets[0] + repeat_seconds - offsets[-1]]
    if (
        offsets[-1] >= repeat_seconds
        or min(gaps) < 5
    ):
        errors.append(
            ValidationError(
                "MOVEMENT_COLLISION",
                "movement offsets must be at least 5 seconds apart",
            )
        )
    for window in windows:
        sector = sectors[window.sector_id]
        if (
            window.movement_behavior != sector.identity.movement_phase_behavior
            or window.runner_opportunity
            != sector.identity.movement_window_opportunity
        ):
            errors.append(
                ValidationError(
                    "IDENTITY_MOVEMENT_MISMATCH",
                    window.sector_id,
                )
            )
        movement_end = window.movement_end_minute
        if movement_end <= window.movement_start_minute:
            movement_end += 60
        bridge_end = window.bridge_open_end_minute
        if bridge_end <= window.bridge_open_start_minute:
            bridge_end += 60
        movement = {
            minute % 60
            for minute in range(window.movement_start_minute, movement_end)
        }
        bridge = {
            minute % 60
            for minute in range(window.bridge_open_start_minute, bridge_end)
        }
        if movement & bridge:
            errors.append(
                ValidationError(
                    "BRIDGE_WINDOW_COLLISION",
                    window.sector_id,
                )
            )

    structure = nx.Graph(
        (element.node_i, element.node_j)
        for element in city.structural_skeleton.elements
    )
    fixed = {
        node.id
        for node in city.structural_skeleton.nodes
        if all(node.fixed)
    }
    if city.core_id not in fixed:
        errors.append(
            ValidationError(
                "STRUCTURAL_SUPPORT_MISSING",
                city.core_id,
            )
        )
    for sector in city.sectors:
        if not nx.has_path(structure, city.core_id, sector.id):
            errors.append(
                ValidationError(
                    "STRUCTURAL_PATH_MISSING",
                    sector.id,
                )
            )
    cases = [case.name for case in city.structural_skeleton.load_cases]
    if len(set(cases)) != len(cases):
        errors.append(
            ValidationError(
                "STRUCTURAL_LOAD_CASE_DUPLICATE",
                "/".join(cases),
            )
        )
    return errors


def validate_city(city: CitySpec) -> list[ValidationError]:
    errors = validate_traceability(city)
    errors.extend(validate_identity(city))
    errors.extend(validate_engineering(city))
    torque_load = sum(
        edge.load
        for edge in city.torque_graph.edges
        if edge.source == city.core_id
    )
    if torque_load > 600:
        errors.append(ValidationError("TORQUE_BUDGET_EXCEEDED", "Ring 4 prototype > 600"))
    return errors
