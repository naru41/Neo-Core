from __future__ import annotations

from neo_core.generator import generate_city
from neo_core.models import PlanningRequirements, StructuralElement
from neo_core.structural import analyze_structure
from neo_core.validators import validate_engineering


def test_phase4_flow_capacity_backup_and_dependencies() -> None:
    city = generate_city(42)
    assert validate_engineering(city) == []
    for flow in (city.torque_graph, city.particle_graph):
        assert all(edge.load <= edge.capacity for edge in flow.edges)
        assert sum(edge.backup for edge in flow.edges) == 8
        for sector in city.sectors:
            primary = next(
                edge
                for edge in flow.edges
                if edge.target == sector.clock_cell.id and not edge.backup
            )
            backup = next(
                edge
                for edge in flow.edges
                if edge.target == sector.clock_cell.id and edge.backup
            )
            assert backup.capacity >= primary.load
    assert len(city.dependency_graph.nodes) == 43


def test_phase4_rejects_overload_and_missing_backup() -> None:
    city = generate_city(42)
    edge = city.torque_graph.edges[0]
    edge.load = edge.capacity + 1
    sector = city.torque_graph.edges[2].target
    primary = next(
        edge
        for edge in city.torque_graph.edges
        if edge.target == sector and not edge.backup
    )
    backup = next(
        edge
        for edge in city.torque_graph.edges
        if edge.target == sector and edge.backup
    )
    backup.capacity = primary.load - 1
    city.particle_graph.edges = [
        edge
        for edge in city.particle_graph.edges
        if not (
            edge.backup
            and edge.target == city.sectors[0].clock_cell.id
        )
    ]
    emergency_route = city.sectors[0].clock_cell.emergency_route
    city.dependency_graph.edges = [
        edge
        for edge in city.dependency_graph.edges
        if edge[1] != emergency_route
    ]
    codes = {error.code for error in validate_engineering(city)}
    assert "FLOW_CAPACITY_EXCEEDED" in codes
    assert "BACKUP_CAPACITY_INSUFFICIENT" in codes
    assert "BACKUP_ROUTE_MISSING" in codes
    assert "DEPENDENCY_PATH_MISSING" in codes


def test_phase4_torque_flow_scales_with_requirement_budget() -> None:
    city = generate_city(
        requirements=PlanningRequirements(torque_budget=120, seed=42)
    )
    assert validate_engineering(city) == []
    assert sum(
        edge.load
        for edge in city.torque_graph.edges
        if edge.source == city.core_id
    ) <= 120


def test_phase4_rejects_flow_imbalance_and_underpowered_spine_backup() -> None:
    city = generate_city(42)
    upstream = city.torque_graph.edges[0]
    upstream.load = 0
    upstream.capacity -= 1
    codes = {error.code for error in validate_engineering(city)}
    assert "FLOW_CONSERVATION_ERROR" in codes
    assert "BACKUP_SOURCE_CAPACITY_INSUFFICIENT" in codes


def test_phase5_rejects_placement_schedule_and_identity_conflicts() -> None:
    city = generate_city(42)
    city.movement_schedule.placements[1].angle_start = 44
    for index, window in enumerate(city.movement_schedule.windows):
        window.movement_offset_seconds = index
    city.movement_schedule.windows[2].bridge_open_start_minute = 10
    city.movement_schedule.windows[2].bridge_open_end_minute = 20
    city.movement_schedule.windows[3].movement_behavior = "wrong behavior"
    codes = {error.code for error in validate_engineering(city)}
    assert {
        "PLACEMENT_COLLISION",
        "MOVEMENT_COLLISION",
        "BRIDGE_WINDOW_COLLISION",
        "IDENTITY_MOVEMENT_MISMATCH",
    } <= codes


def test_phase5_rejects_cross_hour_overlap_and_impossible_clearance() -> None:
    city = generate_city(42)
    city.movement_schedule.placements[0].collision_clearance = 1000
    window = city.movement_schedule.windows[0]
    window.movement_start_minute = 55
    window.movement_end_minute = 5
    window.bridge_open_start_minute = 0
    window.bridge_open_end_minute = 10
    codes = {error.code for error in validate_engineering(city)}
    assert "PLACEMENT_COLLISION" in codes
    assert "BRIDGE_WINDOW_COLLISION" in codes


def test_phase6_opensees_analysis_has_all_required_outputs() -> None:
    city = generate_city(42)
    base = city.structural_skeleton.load_cases[0]
    particle = city.structural_skeleton.load_cases[1]
    particle.nodal_load = base.nodal_load
    particle.damage_modifier = base.damage_modifier
    analysis = analyze_structure(city)
    assert analysis.engine == "OpenSeesPy"
    assert analysis.engine_version == "3.8.0"
    assert [case.case_name for case in analysis.cases] == [
        "base",
        "particle_enhanced",
        "partial_particle_loss",
        "complete_particle_loss",
        "transitional_failure",
    ]
    assert all(case.node_displacements for case in analysis.cases)
    assert all(case.element_forces for case in analysis.cases)
    assert all(case.support_reactions for case in analysis.cases)
    assert all(case.utilization_ratios for case in analysis.cases)
    assert all(not case.failed_elements for case in analysis.cases)
    assert all(not case.unstable_modes for case in analysis.cases)
    assert all(case.particle_dependencies for case in analysis.cases)
    assert analysis.cases[-1].repair_recommendations
    assert max(analysis.cases[1].utilization_ratios.values()) < max(
        analysis.cases[0].utilization_ratios.values()
    )


def test_phase6_uses_truss_elements() -> None:
    city = generate_city(42)
    city.structural_skeleton.elements.append(
        StructuralElement(
            id="STRUCT-TRUSS-TEST",
            node_i="CORE-001",
            node_j="SPINE-01",
            kind="truss",
            area=0.25,
            elastic_modulus=2.0e11,
            moment_of_inertia=0.01,
            capacity=2.5e7,
        )
    )
    analysis = analyze_structure(city)
    assert all("STRUCT-TRUSS-TEST" in case.element_forces for case in analysis.cases)
    assert all(not case.unstable_modes for case in analysis.cases)


def test_phase6_rejects_missing_structural_support() -> None:
    city = generate_city(42)
    city.structural_skeleton.nodes[0].fixed = (False, False, False)
    city.structural_skeleton.load_cases[1].name = "base"
    codes = {error.code for error in validate_engineering(city)}
    assert "STRUCTURAL_SUPPORT_MISSING" in codes
    assert "STRUCTURAL_LOAD_CASE_DUPLICATE" in codes
