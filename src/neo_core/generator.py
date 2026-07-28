from __future__ import annotations

import hashlib
import random
from math import cos, radians, sin

from .models import (
    CitySpec,
    ClockCell,
    DesignProposal,
    FlowEdge,
    FlowGraph,
    GraphSignature,
    MovementSchedule,
    MovementWindow,
    PlanningRequirements,
    Quarter,
    Ring,
    Sector,
    SectorIdentity,
    SectorPlacement,
    Spine,
    StructuralElement,
    StructuralLoadCase,
    StructuralNode,
    StructuralSkeleton,
)
from .planning import require_prototype_scope

DISTRICTS = ["Machinist Guild", "Press Ring", "Brass Bazaar", "Citizen Slumber"]
QUARTERS = [
    (
        "The Ink and Brass Quarter",
        "independent publishing and covert engineering",
        "The Twelve-Drum Printing Tower",
        "censorship versus underground publication",
        "intermittent press-cycle torque",
        "low-output Particle masking",
    ),
    (
        "The Steam Ledger Quarter",
        "public utilities and contested commerce",
        "The Counterweighted Exchange",
        "guild ownership versus public access",
        "shared flywheel auction cycles",
        "pressure-balanced Particle distribution",
    ),
]

TRAITS = {
    "architectural_language": [
        "riveted gothic arcades", "terraced printworks", "folding bazaar frames",
        "red-brick thermal courts", "brass truss ateliers", "stacked paper vaults",
        "telescoping market halls", "counterweighted bath towers",
    ],
    "primary_landmark": [
        "walking calibration crane", "rotating print cylinder", "folding spice clock",
        "suspended communal boiler", "oscillating guild observatory", "ink-pressure bell",
        "telescoping auction mast", "inverted water clock",
    ],
    "street_topology": [
        "radial workshop ladder", "radial alley spiral", "folding market grid",
        "thermal courtyard loop", "split-level gear fan", "offset archive braid",
        "telescoping arcade chain", "counterweight terrace switchback",
    ],
    "vertical_profile": [
        "stepped lowrise", "terraced midrise", "layered canopy", "sunken residential",
        "cantilevered midrise", "stacked narrow towers", "vaulted high market",
        "descending bath terraces",
    ],
    "mechanical_signature": [
        "walking cranes", "reciprocating press shafts", "retractable market lanes",
        "counterweighted heat towers", "oscillating workshop floors", "sliding archive plates",
        "telescoping vendor bridges", "inverted water elevators",
    ],
    "particle_signature": [
        "binding sparks", "low Particle noise", "magnetic price tags", "thermal mass offset",
        "inertial tool suspension", "masked conduit pulses", "frictionless cargo rails",
        "chrono-stable water columns",
    ],
    "local_hazard": [
        "crane sweep", "paper dust ignition", "magnetic cargo surge", "steam pressure rupture",
        "tool rack oscillation", "ink pump flooding", "collapsing vendor bridge",
        "counterweight runaway",
    ],
    "security_style": [
        "guild sentries", "civil patrol and censors", "merchant bond guards",
        "neighborhood watch", "apprentice checkpoint", "archive inspectors",
        "auction automata", "utility wardens",
    ],
    "primary_gameplay_route": [
        "crane arm to gear loft", "roofline to press belts", "stall canopy to cargo rail",
        "boiler trench to bath roof", "tool gantry to observatory", "archive slot to bell frame",
        "vendor bridge to auction mast", "water lift to terrace vents",
    ],
    "failure_signature": [
        "crane lock cascade", "ink pump flood and belt jam", "magnetic crate avalanche",
        "boiler pressure route split", "floor oscillation overload", "archive plate seizure",
        "market bridge misalignment", "water clock counterweight runaway",
    ],
}

LAYOUT_SHAPES = [
    [1, 1, 2, 3],
    [1, 2, 2, 4],
    [1, 2, 3, 5],
    [1, 3, 4, 6],
    [2, 3, 4, 7],
    [1, 4, 5, 7],
    [2, 4, 6, 9],
    [3, 5, 7, 11],
]

QUARTER_LAYOUTS = [
    [2, 3, 5, 7, 11],
    [2, 4, 7, 11, 16],
]


def _stable_seed(
    city_seed: int,
    ring_id: str,
    sector_id: str,
    quarter_id: str,
) -> int:
    source = f"{city_seed}|{ring_id}|{sector_id}|{quarter_id}"
    return int.from_bytes(hashlib.sha256(source.encode()).digest()[:8], "big")


def _graph(node_count: int, close_loop: bool = False) -> GraphSignature:
    nodes = [f"N{index}" for index in range(node_count)]
    edges = [(nodes[index], nodes[index + 1]) for index in range(node_count - 1)]
    if close_loop and node_count > 2:
        edges.append((nodes[-1], nodes[0]))
    return GraphSignature(nodes=nodes, edges=edges)


def generate_ring(requirements: PlanningRequirements) -> Ring:
    return Ring(
        sector_count=requirements.sector_count,
        spine_ids=[f"SPINE-{index + 1:02d}" for index in range(requirements.spine_count)],
    )


def generate_city(
    seed: int = 42,
    proposal: DesignProposal | None = None,
    requirements: PlanningRequirements | None = None,
) -> CitySpec:
    requirements = requirements or PlanningRequirements(seed=seed)
    require_prototype_scope(requirements)
    seed = requirements.seed
    rng = random.Random(seed)
    quarter_templates = (
        [
            (
                quarter.name,
                quarter.shared_theme,
                quarter.shared_landmark,
                quarter.shared_conflict,
                quarter.shared_torque_concept,
                quarter.shared_particle_concept,
            )
            for quarter in proposal.quarters
        ]
        if proposal
        else QUARTERS.copy()
    )
    rng.shuffle(quarter_templates)
    sectors: list[Sector] = []
    quarters: list[Quarter] = []

    for quarter_index in range(2):
        quarter_id = f"R4-Q{quarter_index + 1:02d}"
        district_order = DISTRICTS.copy()
        rng.shuffle(district_order)
        sector_ids: list[str] = []
        quarter = quarter_templates[quarter_index]

        for local_index, district in enumerate(district_order):
            index = quarter_index * 4 + local_index
            variant = (index + seed) % len(LAYOUT_SHAPES)
            sector_id = f"R4-S{index + 1:03d}"
            spine_id = f"SPINE-{quarter_index + 1:02d}"
            sector_ids.append(sector_id)
            traits = {name: values[variant] for name, values in TRAITS.items()}
            landmark = traits["primary_landmark"]
            identity_seed = _stable_seed(seed, "R4", sector_id, quarter_id)

            identity = SectorIdentity(
                identity_id=f"IDENTITY-{sector_id}",
                identity_seed=identity_seed,
                identity_name=landmark.title(),
                district_family=district,
                cultural_theme=quarter[1],
                historical_origin=f"Ring 4 expansion record {variant + 17}",
                dominant_profession=district.lower(),
                social_class="Bourgeoisie",
                secondary_landmark=f"{district} service chronometer {index + 1}",
                layout_shape=LAYOUT_SHAPES[variant],
                street_graph=_graph(variant + 4, close_loop=variant % 2 == 0),
                traversal_graph=_graph(variant + 3, close_loop=variant % 3 == 0),
                torque_behavior=f"torque phase {variant + 1}",
                lighting_signature=f"brass lumen phase {variant + 1}",
                sound_signature=f"mechanical cadence {variant + 1}",
                weather_exposure=f"shielded exposure band {variant % 3 + 1}",
                public_activity=f"{district} public cycle",
                black_market_activity=f"unlicensed exchange route {variant + 1}",
                daily_schedule=f"work cycle offset minute {5 + variant * 3}",
                movement_phase_behavior=f"route shift pattern {variant + 1}",
                movement_window_opportunity=f"alignment window {variant + 1}",
                secondary_gameplay_route=f"maintenance bypass {variant + 1}",
                parkour_signature=f"momentum chain {variant + 1}",
                combat_signature=f"cover geometry {variant + 1}",
                stealth_signature=f"machine shadow path {variant + 1}",
                loot_signature=f"{district} component cache {variant + 1}",
                repair_signature=f"service clearance sequence {variant + 1}",
                narrative_hook=f"Disengagement ledger fragment {variant + 1}",
                faction_presence="Independent Guilds",
                color_material_palette=f"oxidized brass palette {variant + 1}",
                silhouette_profile=f"clock profile {variant + 1}",
                tags=[
                    district.lower().replace(" ", "_"),
                    f"quarter_{quarter_index + 1}",
                    f"identity_{identity_seed % 10007}",
                ],
                landmark_tags=[
                    landmark.split()[0],
                    traits["mechanical_signature"].split()[0],
                ],
                **traits,
            )
            sectors.append(
                Sector(
                    id=sector_id,
                    quarter_id=quarter_id,
                    spine_id=spine_id,
                    clock_cell=ClockCell(
                        id=f"CELL-{sector_id}",
                        structural_platform=f"PLATFORM-{sector_id}",
                        torque_input=f"{spine_id}/TORQUE/{sector_id}",
                        torque_output=f"{sector_id}/TORQUE/LOCAL",
                        torque_junction=f"TORQUE-JUNCTION-{sector_id}",
                        particle_input=f"{spine_id}/PARTICLE/{sector_id}",
                        particle_output=f"{sector_id}/PARTICLE/LOCAL",
                        particle_junction=f"PARTICLE-JUNCTION-{sector_id}",
                        locking_clutch=f"CLUTCH-{sector_id}",
                        maintenance_route=f"MAINT-{sector_id}",
                        public_route=f"PUBLIC-{sector_id}",
                        emergency_route=f"EMERGENCY-{sector_id}",
                        damage_boundary=f"DAMAGE-BOUNDARY-{sector_id}",
                        dependency_list=[spine_id, f"PLATFORM-{sector_id}"],
                        construction_sequence=[
                            "structural_platform",
                            "torque_junction",
                            "particle_junction",
                            "route_clearance",
                        ],
                        failure_states=["torque_starvation", identity.failure_signature],
                        repair_clearance=f"CLEARANCE-{sector_id}",
                    ),
                    identity=identity,
                )
            )

        quarters.append(
            Quarter(
                id=quarter_id,
                name=quarter[0],
                cultural_identity=quarter[1],
                shared_theme=quarter[1],
                shared_landmark=quarter[2],
                shared_conflict=quarter[3],
                shared_torque_concept=quarter[4],
                shared_particle_concept=quarter[5],
                architectural_language=f"quarter architecture {quarter_index + 1}",
                street_topology=f"quarter street system {quarter_index + 1}",
                maintenance_layout=f"quarter maintenance circuit {quarter_index + 1}",
                traversal_pattern=f"quarter traversal circuit {quarter_index + 1}",
                mechanical_behavior=f"quarter mechanism cycle {quarter_index + 1}",
                movement_behavior=f"quarter movement phase {quarter_index + 1}",
                failure_pattern=f"quarter failure cascade {quarter_index + 1}",
                layout_shape=QUARTER_LAYOUTS[quarter_index],
                    tags=[
                        f"quarter_{quarter_index + 1}",
                        quarter[1].split()[0],
                        quarter[2].split()[0],
                    ],
                sector_ids=sector_ids,
            )
        )

    torque_sector_load = requirements.torque_budget / 12
    torque_spine_load = torque_sector_load * 4
    spines = [
        Spine(
            id=f"SPINE-{index + 1:02d}",
            torque_capacity=torque_sector_load * requirements.sector_count,
            particle_capacity=300,
        )
        for index in range(requirements.spine_count)
    ]
    flow_nodes = [
        "CORE-001",
        *(spine.id for spine in spines),
        *(sector.clock_cell.id for sector in sectors),
        *(sector.id for sector in sectors),
    ]
    dependency_nodes = [
        *flow_nodes,
        *(
            route
            for sector in sectors
            for route in (
                sector.clock_cell.public_route,
                sector.clock_cell.maintenance_route,
                sector.clock_cell.emergency_route,
            )
        ),
    ]
    structural_nodes = [
        StructuralNode(id="CORE-001", x=0, y=0, fixed=(True, True, True)),
        *[
            StructuralNode(
                id=spine.id,
                x=50 * cos(radians(90 + index * 180)),
                y=50 * sin(radians(90 + index * 180)),
            )
            for index, spine in enumerate(spines)
        ],
        *[
            StructuralNode(
                id=sector.id,
                x=100 * cos(radians(index * 45 + 22.5)),
                y=100 * sin(radians(index * 45 + 22.5)),
            )
            for index, sector in enumerate(sectors)
        ],
    ]

    return CitySpec(
        prototype_name=proposal.prototype_name if proposal else "Ring 4 Walkable Prototype",
        seed=seed,
        ring=generate_ring(requirements),
        spines=spines,
        quarters=quarters,
        sectors=sectors,
        torque_graph=FlowGraph(
            kind="torque",
            nodes=flow_nodes,
            edges=[
                *[
                    FlowEdge(
                        source="CORE-001",
                        target=spine.id,
                        capacity=spine.torque_capacity,
                        load=torque_spine_load,
                    )
                    for spine in spines
                ],
                *[
                    edge
                    for sector in sectors
                    for edge in (
                        FlowEdge(
                            source=sector.spine_id,
                            target=sector.clock_cell.id,
                            capacity=torque_sector_load * 1.5,
                            load=torque_sector_load,
                        ),
                        FlowEdge(
                            source=next(
                                spine.id for spine in spines if spine.id != sector.spine_id
                            ),
                            target=sector.clock_cell.id,
                            capacity=torque_sector_load,
                            load=0,
                            backup=True,
                        ),
                        FlowEdge(
                            source=sector.clock_cell.id,
                            target=sector.id,
                            capacity=torque_sector_load * 1.2,
                            load=torque_sector_load,
                        ),
                    )
                ],
            ],
        ),
        particle_graph=FlowGraph(
            kind="particle",
            nodes=flow_nodes,
            edges=[
                *[
                    FlowEdge(
                        source="CORE-001",
                        target=spine.id,
                        capacity=spine.particle_capacity,
                        load=128,
                    )
                    for spine in spines
                ],
                *[
                    edge
                    for sector in sectors
                    for edge in (
                        FlowEdge(
                            source=sector.spine_id,
                            target=sector.clock_cell.id,
                            capacity=48,
                            load=32,
                        ),
                        FlowEdge(
                            source=next(
                                spine.id for spine in spines if spine.id != sector.spine_id
                            ),
                            target=sector.clock_cell.id,
                            capacity=32,
                            load=0,
                            backup=True,
                        ),
                        FlowEdge(
                            source=sector.clock_cell.id,
                            target=sector.id,
                            capacity=40,
                            load=32,
                        ),
                    )
                ],
            ],
        ),
        dependency_graph=GraphSignature(
            nodes=dependency_nodes,
            edges=[
                *[("CORE-001", spine.id) for spine in spines],
                *[
                    edge
                    for sector in sectors
                    for edge in (
                        (sector.spine_id, sector.clock_cell.id),
                        (sector.clock_cell.id, sector.id),
                        (sector.clock_cell.id, sector.clock_cell.public_route),
                        (sector.clock_cell.id, sector.clock_cell.maintenance_route),
                        (sector.clock_cell.id, sector.clock_cell.emergency_route),
                        (sector.clock_cell.public_route, sector.id),
                        (sector.clock_cell.maintenance_route, sector.id),
                        (sector.clock_cell.emergency_route, sector.id),
                    )
                ],
            ],
        ),
        movement_schedule=MovementSchedule(
            placements=[
                SectorPlacement(
                    sector_id=sector.id,
                    angle_start=index * 45,
                    angle_end=(index + 1) * 45,
                    inner_radius=90,
                    outer_radius=130,
                    collision_clearance=2,
                )
                for index, sector in enumerate(sectors)
            ],
            windows=[
                MovementWindow(
                    sector_id=sector.id,
                    movement_offset_seconds=index * 5,
                    movement_behavior=sector.identity.movement_phase_behavior,
                    runner_opportunity=sector.identity.movement_window_opportunity,
                )
                for index, sector in enumerate(sectors)
            ],
        ),
        structural_skeleton=StructuralSkeleton(
            nodes=structural_nodes,
            elements=[
                *[
                    StructuralElement(
                        id=f"STRUCT-{spine.id}",
                        node_i="CORE-001",
                        node_j=spine.id,
                        area=0.8,
                        elastic_modulus=2.0e11,
                        moment_of_inertia=0.2,
                        capacity=8.0e7,
                    )
                    for spine in spines
                ],
                *[
                    StructuralElement(
                        id=f"STRUCT-{sector.id}",
                        node_i=sector.spine_id,
                        node_j=sector.id,
                        area=0.5,
                        elastic_modulus=2.0e11,
                        moment_of_inertia=0.1,
                        capacity=5.0e7,
                    )
                    for sector in sectors
                ],
            ],
            load_cases=[
                StructuralLoadCase(
                    name="base",
                    particle_availability=0,
                    damage_modifier=1,
                    nodal_load=10_000,
                ),
                StructuralLoadCase(
                    name="particle_enhanced",
                    particle_availability=1,
                    damage_modifier=1,
                    nodal_load=8_000,
                ),
                StructuralLoadCase(
                    name="partial_particle_loss",
                    particle_availability=0.5,
                    damage_modifier=0.9,
                    nodal_load=9_000,
                ),
                StructuralLoadCase(
                    name="complete_particle_loss",
                    particle_availability=0,
                    damage_modifier=0.8,
                    nodal_load=10_000,
                ),
                StructuralLoadCase(
                    name="transitional_failure",
                    particle_availability=0.25,
                    damage_modifier=0.65,
                    nodal_load=12_000,
                ),
            ],
        ),
    )
