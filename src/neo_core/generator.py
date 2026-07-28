from __future__ import annotations

import hashlib
import random

from .models import (
    CitySpec,
    ClockCell,
    DesignProposal,
    GraphSignature,
    PlanningRequirements,
    Quarter,
    Ring,
    Sector,
    SectorIdentity,
    Spine,
)
from .planning import require_phase3_scope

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
    require_phase3_scope(requirements)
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

    return CitySpec(
        prototype_name=proposal.prototype_name if proposal else "Ring 4 Walkable Prototype",
        seed=seed,
        ring=generate_ring(requirements),
        spines=[
            Spine(
                id=f"SPINE-{index + 1:02d}",
                torque_capacity=requirements.torque_budget / requirements.spine_count,
                particle_capacity=300,
            )
            for index in range(requirements.spine_count)
        ],
        quarters=quarters,
        sectors=sectors,
    )
