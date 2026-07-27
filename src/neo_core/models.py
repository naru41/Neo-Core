from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class ClockCell(BaseModel):
    id: str
    structural_platform: str
    torque_input: str
    particle_input: str
    locking_clutch: str
    maintenance_route: str
    public_route: str
    emergency_route: str
    failure_states: list[str] = Field(min_length=2)
    repair_clearance: str


class SectorIdentity(BaseModel):
    identity_id: str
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
    vertical_profile: str
    mechanical_signature: str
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

    def fingerprint(self) -> dict[str, object]:
        return {
            "district_family": self.district_family,
            "topology": self.street_topology,
            "layout_shape": self.layout_shape,
            "vertical_profile": self.vertical_profile,
            "landmark": self.primary_landmark,
            "mechanical_signature": self.mechanical_signature,
            "particle_signature": self.particle_signature,
            "hazard": self.local_hazard,
            "security": self.security_style,
            "traversal": self.primary_gameplay_route,
            "failure": self.failure_signature,
        }


class Spine(BaseModel):
    id: str
    core_id: Literal["CORE-001"] = "CORE-001"
    torque_capacity: float = Field(gt=0)
    particle_capacity: float = Field(gt=0)


class Ring(BaseModel):
    id: Literal["R4"] = "R4"
    name: Literal["The Bourgeois Axle"] = "The Bourgeois Axle"
    rotation: Literal["counter-clockwise"] = "counter-clockwise"
    sector_count: int = Field(default=8, ge=1)
    spine_ids: list[str] = Field(min_length=2, max_length=2)


class Sector(BaseModel):
    id: str
    ring_id: Literal["R4"] = "R4"
    quarter_id: str
    spine_id: str
    clock_cell: ClockCell
    identity: SectorIdentity


class Quarter(BaseModel):
    id: str
    name: str
    shared_theme: str
    shared_landmark: str
    shared_conflict: str
    shared_torque_concept: str
    shared_particle_concept: str
    sector_ids: list[str] = Field(min_length=4, max_length=4)
    identity_similarity_limit: float = 0.55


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


class CitySpec(BaseModel):
    schema_version: Literal["0.1.0"] = "0.1.0"
    city_name: Literal["Grand Drive"] = "Grand Drive"
    prototype_name: str = "Ring 4 Walkable Prototype"
    seed: int
    core_id: Literal["CORE-001"] = "CORE-001"
    ring: Ring
    spines: list[Spine] = Field(min_length=2, max_length=2)
    quarters: list[Quarter] = Field(min_length=2, max_length=2)
    sectors: list[Sector] = Field(min_length=8, max_length=8)
