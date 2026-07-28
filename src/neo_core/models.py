from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints, model_validator

SpineId = Annotated[str, StringConstraints(pattern=r"^SPINE-\d{2}$")]
SectorId = Annotated[str, StringConstraints(pattern=r"^R4-S\d{3}$")]
QuarterId = Annotated[str, StringConstraints(pattern=r"^R4-Q\d{2}$")]
ClockCellId = Annotated[str, StringConstraints(pattern=r"^CELL-R4-S\d{3}$")]
IdentityId = Annotated[str, StringConstraints(pattern=r"^IDENTITY-R4-S\d{3}$")]


class UnitSystem(BaseModel):
    length: Literal["meter"] = "meter"
    mass: Literal["kilogram"] = "kilogram"
    time: Literal["second"] = "second"
    force: Literal["newton"] = "newton"
    torque: Literal["newton_meter"] = "newton_meter"
    particle_flow: Literal["particle_unit_per_second"] = "particle_unit_per_second"


class GraphSignature(BaseModel):
    nodes: list[str] = Field(min_length=2)
    edges: list[tuple[str, str]] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_graph(self) -> "GraphSignature":
        if len(set(self.nodes)) != len(self.nodes):
            raise ValueError("graph node IDs must be unique")
        node_ids = set(self.nodes)
        if any(source not in node_ids or target not in node_ids for source, target in self.edges):
            raise ValueError("graph edges must reference declared nodes")
        if len(set(self.edges)) != len(self.edges):
            raise ValueError("graph edges must be unique")
        return self


class ClockCell(BaseModel):
    id: ClockCellId
    structural_platform: str
    torque_input: str
    torque_output: str
    torque_junction: str
    particle_input: str
    particle_output: str
    particle_junction: str
    locking_clutch: str
    maintenance_route: str
    public_route: str
    emergency_route: str
    damage_boundary: str
    dependency_list: list[str] = Field(min_length=1)
    construction_sequence: list[str] = Field(min_length=1)
    failure_states: list[str] = Field(min_length=2)
    repair_clearance: str


class SectorIdentity(BaseModel):
    identity_id: IdentityId
    identity_seed: int
    identity_name: str
    district_family: str
    cultural_theme: str
    historical_origin: str
    dominant_profession: str
    social_class: str
    architectural_language: str
    primary_landmark: str
    secondary_landmark: str
    street_topology: str
    layout_shape: list[int] = Field(min_length=4)
    street_graph: GraphSignature
    traversal_graph: GraphSignature
    vertical_profile: str
    mechanical_signature: str
    torque_behavior: str
    particle_signature: str
    lighting_signature: str
    sound_signature: str
    weather_exposure: str
    local_hazard: str
    security_style: str
    public_activity: str
    black_market_activity: str
    daily_schedule: str
    movement_phase_behavior: str
    movement_window_opportunity: str
    primary_gameplay_route: str
    secondary_gameplay_route: str
    parkour_signature: str
    combat_signature: str
    stealth_signature: str
    loot_signature: str
    failure_signature: str
    repair_signature: str
    narrative_hook: str
    faction_presence: str
    color_material_palette: str
    silhouette_profile: str
    tags: list[str] = Field(min_length=3)
    landmark_tags: list[str] = Field(min_length=2)

    def fingerprint(self) -> dict[str, object]:
        return {
            "district_family": self.district_family,
            "topology": self.street_topology,
            "layout_shape": self.layout_shape,
            "vertical_profile": self.vertical_profile,
            "landmark": self.primary_landmark,
            "mechanical_signature": self.mechanical_signature,
            "torque_behavior": self.torque_behavior,
            "particle_signature": self.particle_signature,
            "hazard": self.local_hazard,
            "security": self.security_style,
            "traversal": self.primary_gameplay_route,
            "combat": self.combat_signature,
            "stealth": self.stealth_signature,
            "sound": self.sound_signature,
            "lighting": self.lighting_signature,
            "palette": self.color_material_palette,
            "social": self.public_activity,
            "history": self.historical_origin,
            "failure": self.failure_signature,
            "loot": self.loot_signature,
            "movement_window": self.movement_window_opportunity,
        }


class Spine(BaseModel):
    id: SpineId
    core_id: Literal["CORE-001"] = "CORE-001"
    torque_capacity: float = Field(gt=0)
    particle_capacity: float = Field(gt=0)


class Ring(BaseModel):
    id: Literal["R4"] = "R4"
    name: Literal["The Bourgeois Axle"] = "The Bourgeois Axle"
    rotation: Literal["counter-clockwise"] = "counter-clockwise"
    sector_count: int = Field(default=8, ge=1)
    spine_ids: list[SpineId] = Field(min_length=2, max_length=2)


class Sector(BaseModel):
    id: SectorId
    ring_id: Literal["R4"] = "R4"
    quarter_id: QuarterId
    spine_id: SpineId
    clock_cell: ClockCell
    identity: SectorIdentity


class Quarter(BaseModel):
    id: QuarterId
    name: str
    cultural_identity: str
    shared_theme: str
    shared_landmark: str
    shared_conflict: str
    shared_torque_concept: str
    shared_particle_concept: str
    architectural_language: str
    street_topology: str
    maintenance_layout: str
    traversal_pattern: str
    mechanical_behavior: str
    movement_behavior: str
    failure_pattern: str
    layout_shape: list[int] = Field(min_length=4)
    tags: list[str] = Field(min_length=3)
    sector_ids: list[SectorId] = Field(min_length=4, max_length=4)
    identity_similarity_limit: Literal[0.55] = 0.55

    def fingerprint(self) -> dict[str, object]:
        return {
            "cultural_identity": self.cultural_identity,
            "shared_theme": self.shared_theme,
            "shared_landmark": self.shared_landmark,
            "shared_conflict": self.shared_conflict,
            "shared_torque_concept": self.shared_torque_concept,
            "shared_particle_concept": self.shared_particle_concept,
            "architectural_language": self.architectural_language,
            "street_topology": self.street_topology,
            "maintenance_layout": self.maintenance_layout,
            "traversal_pattern": self.traversal_pattern,
            "mechanical_behavior": self.mechanical_behavior,
            "movement_behavior": self.movement_behavior,
            "failure_pattern": self.failure_pattern,
        }


class QuarterProposal(BaseModel):
    name: str
    shared_theme: str
    shared_landmark: str
    shared_conflict: str
    shared_torque_concept: str
    shared_particle_concept: str


class DesignProposal(BaseModel):
    prototype_name: str
    quarters: list[QuarterProposal] = Field(min_length=2, max_length=2)


class PlanningRequirements(BaseModel):
    ring_id: Literal["R4"] = "R4"
    sector_count: int = Field(default=8, ge=1)
    spine_count: int = Field(default=2, ge=1)
    torque_budget: float = Field(default=600, gt=0)
    seed: int = 42


class FlowEdge(BaseModel):
    source: str
    target: str
    capacity: float = Field(gt=0)
    load: float = Field(ge=0)
    backup: bool = False


class FlowGraph(BaseModel):
    kind: Literal["torque", "particle"]
    nodes: list[str] = Field(min_length=2)
    edges: list[FlowEdge] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_graph(self) -> "FlowGraph":
        if len(set(self.nodes)) != len(self.nodes):
            raise ValueError(f"{self.kind} graph node IDs must be unique")
        node_ids = set(self.nodes)
        pairs = [(edge.source, edge.target, edge.backup) for edge in self.edges]
        if any(edge.source not in node_ids or edge.target not in node_ids for edge in self.edges):
            raise ValueError(f"{self.kind} graph edges must reference declared nodes")
        if len(set(pairs)) != len(pairs):
            raise ValueError(f"{self.kind} graph edges must be unique")
        return self


class SectorPlacement(BaseModel):
    sector_id: SectorId
    angle_start: float = Field(ge=0, lt=360)
    angle_end: float = Field(gt=0, le=360)
    inner_radius: float = Field(gt=0)
    outer_radius: float = Field(gt=0)
    collision_clearance: float = Field(gt=0)

    @model_validator(mode="after")
    def validate_bounds(self) -> "SectorPlacement":
        if self.angle_end <= self.angle_start:
            raise ValueError("sector angle end must be after start")
        if self.outer_radius <= self.inner_radius:
            raise ValueError("sector outer radius must exceed inner radius")
        return self


class MovementWindow(BaseModel):
    sector_id: SectorId
    movement_offset_seconds: int = Field(ge=0)
    warning_minute: int = Field(default=55, ge=0, lt=60)
    movement_start_minute: int = Field(default=5, ge=0, lt=60)
    movement_end_minute: int = Field(default=15, ge=0, lt=60)
    bridge_open_start_minute: int = Field(default=20, ge=0, lt=60)
    bridge_open_end_minute: int = Field(default=50, ge=0, lt=60)
    movement_behavior: str
    runner_opportunity: str


class MovementSchedule(BaseModel):
    ring_id: Literal["R4"] = "R4"
    repeat_minutes: Literal[60] = 60
    placements: list[SectorPlacement] = Field(min_length=8, max_length=8)
    windows: list[MovementWindow] = Field(min_length=8, max_length=8)


class StructuralNode(BaseModel):
    id: str
    x: float
    y: float
    fixed: tuple[bool, bool, bool] = (False, False, False)


class StructuralElement(BaseModel):
    id: str
    node_i: str
    node_j: str
    kind: Literal["beam_column", "truss"] = "beam_column"
    area: float = Field(gt=0)
    elastic_modulus: float = Field(gt=0)
    moment_of_inertia: float = Field(gt=0)
    capacity: float = Field(gt=0)
    particle_dependency: bool = True


class StructuralLoadCase(BaseModel):
    name: Literal[
        "base",
        "particle_enhanced",
        "partial_particle_loss",
        "complete_particle_loss",
        "transitional_failure",
    ]
    particle_availability: float = Field(ge=0, le=1)
    damage_modifier: float = Field(gt=0, le=1)
    nodal_load: float = Field(gt=0)


class StructuralSkeleton(BaseModel):
    nodes: list[StructuralNode] = Field(min_length=3)
    elements: list[StructuralElement] = Field(min_length=2)
    load_cases: list[StructuralLoadCase] = Field(min_length=5, max_length=5)

    @model_validator(mode="after")
    def validate_structure(self) -> "StructuralSkeleton":
        node_ids = [node.id for node in self.nodes]
        element_ids = [element.id for element in self.elements]
        if len(set(node_ids)) != len(node_ids):
            raise ValueError("structural node IDs must be unique")
        if len(set(element_ids)) != len(element_ids):
            raise ValueError("structural element IDs must be unique")
        known = set(node_ids)
        if any(
            element.node_i not in known or element.node_j not in known
            for element in self.elements
        ):
            raise ValueError("structural elements must reference declared nodes")
        return self


class StructuralCaseResult(BaseModel):
    case_name: str
    node_displacements: dict[str, list[float]]
    element_forces: dict[str, list[float]]
    support_reactions: dict[str, list[float]]
    utilization_ratios: dict[str, float]
    failed_elements: list[str]
    unstable_modes: list[str]
    particle_dependencies: list[str]
    repair_recommendations: list[str]


class StructuralAnalysis(BaseModel):
    engine: Literal["OpenSeesPy"]
    engine_version: str
    cases: list[StructuralCaseResult] = Field(min_length=5, max_length=5)


class CitySpec(BaseModel):
    schema_version: Literal["0.2.0"] = "0.2.0"
    city_name: Literal["Grand Drive"] = "Grand Drive"
    prototype_name: str = "Ring 4 Walkable Prototype"
    seed: int
    core_id: Literal["CORE-001"] = "CORE-001"
    units: UnitSystem = Field(default_factory=UnitSystem)
    ring: Ring
    spines: list[Spine] = Field(min_length=2, max_length=2)
    quarters: list[Quarter] = Field(min_length=2, max_length=2)
    sectors: list[Sector] = Field(min_length=8, max_length=8)
    torque_graph: FlowGraph
    particle_graph: FlowGraph
    dependency_graph: GraphSignature
    movement_schedule: MovementSchedule
    structural_skeleton: StructuralSkeleton

    @model_validator(mode="after")
    def validate_integrity(self) -> "CitySpec":
        spine_ids = [spine.id for spine in self.spines]
        quarter_ids = [quarter.id for quarter in self.quarters]
        sector_ids = [sector.id for sector in self.sectors]
        clock_cell_ids = [sector.clock_cell.id for sector in self.sectors]
        identity_ids = [sector.identity.identity_id for sector in self.sectors]
        for name, values in (
            ("spine", spine_ids),
            ("quarter", quarter_ids),
            ("sector", sector_ids),
            ("Clock Cell", clock_cell_ids),
            ("identity", identity_ids),
        ):
            if len(set(values)) != len(values):
                raise ValueError(f"{name} IDs must be unique")

        if set(self.ring.spine_ids) != set(spine_ids):
            raise ValueError("Ring spine IDs must match declared spines")
        if self.ring.sector_count != len(sector_ids):
            raise ValueError("Ring sector count must match declared sectors")
        for items, name in (
            (self.movement_schedule.placements, "placement"),
            (self.movement_schedule.windows, "movement window"),
        ):
            item_sector_ids = [item.sector_id for item in items]
            if set(item_sector_ids) != set(sector_ids) or len(set(item_sector_ids)) != len(
                item_sector_ids
            ):
                raise ValueError(f"{name} sector IDs must match declared sectors")
        quarter_sector_ids = [
            sector_id for quarter in self.quarters for sector_id in quarter.sector_ids
        ]
        if len(set(quarter_sector_ids)) != len(quarter_sector_ids):
            raise ValueError("Quarter sector IDs must not overlap")
        if set(quarter_sector_ids) != set(sector_ids):
            raise ValueError("Quarters must contain every declared sector exactly once")

        quarters = {quarter.id: quarter for quarter in self.quarters}
        for sector in self.sectors:
            if sector.spine_id not in spine_ids:
                raise ValueError(f"{sector.id} references an unknown spine")
            if sector.quarter_id not in quarters:
                raise ValueError(f"{sector.id} references an unknown quarter")
            if sector.id not in quarters[sector.quarter_id].sector_ids:
                raise ValueError(f"{sector.id} is not assigned to its declared quarter")
            if sector.clock_cell.id != f"CELL-{sector.id}":
                raise ValueError(f"{sector.id} has a mismatched Clock Cell ID")
            if sector.identity.identity_id != f"IDENTITY-{sector.id}":
                raise ValueError(f"{sector.id} has a mismatched identity ID")
        return self
