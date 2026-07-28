from __future__ import annotations

import re

from .models import CitySpec, GraphSignature
from .validators import validate_identity


def repair_city(city: CitySpec) -> CitySpec:
    repaired = city.model_copy(deep=True)
    sectors = {sector.id: sector for sector in repaired.sectors}
    quarters = {quarter.id: quarter for quarter in repaired.quarters}
    required_districts = [
        "Machinist Guild",
        "Press Ring",
        "Brass Bazaar",
        "Citizen Slumber",
    ]

    for _ in range(3):
        for quarter in repaired.quarters:
            members = [sectors[sector_id] for sector_id in quarter.sector_ids]
            missing = [
                district
                for district in required_districts
                if district not in {sector.identity.district_family for sector in members}
            ]
            seen: set[str] = set()
            for sector in members:
                district = sector.identity.district_family
                if district in seen and missing:
                    sector.identity.district_family = missing.pop(0)
                seen.add(sector.identity.district_family)

        errors = validate_identity(repaired)
        if not errors:
            return repaired
        for error in errors:
            sector_ids = re.findall(r"R4-S\d{3}", error.message)
            if len(sector_ids) >= 2:
                sector = sectors[sector_ids[1]]
                number = int(sector.id[-3:])
                identity = sector.identity
                identity.street_topology = f"repaired radial topology {number}"
                identity.layout_shape = [
                    number + 1,
                    number + 3,
                    number + 7,
                    number + 12,
                    number + 18,
                ]
                identity.vertical_profile = f"repaired vertical profile {number}"
                identity.primary_landmark = f"repaired kinetic landmark {number}"
                identity.landmark_tags = ["repaired", f"landmark_{number}"]
                identity.mechanical_signature = f"repaired mechanism cycle {number}"
                identity.torque_behavior = f"repaired torque behavior {number}"
                identity.particle_signature = f"repaired Particle phase {number}"
                identity.local_hazard = f"repaired local hazard {number}"
                identity.security_style = f"repaired security pattern {number}"
                identity.primary_gameplay_route = f"repaired traversal loop {number}"
                identity.combat_signature = f"repaired combat geometry {number}"
                identity.stealth_signature = f"repaired stealth geometry {number}"
                identity.sound_signature = f"repaired soundscape {number}"
                identity.lighting_signature = f"repaired lighting {number}"
                identity.color_material_palette = f"repaired palette {number}"
                identity.public_activity = f"repaired public activity {number}"
                identity.historical_origin = f"repaired history {number}"
                identity.failure_signature = f"repaired failure cascade {number}"
                identity.loot_signature = f"repaired loot profile {number}"
                identity.movement_window_opportunity = f"repaired movement window {number}"
                identity.tags = ["repaired", f"sector_{number}", f"identity_{number}"]
                identity.street_graph = GraphSignature(
                    nodes=[f"N{index}" for index in range(number + 12)],
                    edges=[
                        (f"N{index}", f"N{index + 1}")
                        for index in range(number + 11)
                    ],
                )
                identity.traversal_graph = GraphSignature(
                    nodes=[f"T{index}" for index in range(number + 10)],
                    edges=[
                        (f"T{index}", f"T{index + 1}")
                        for index in range(number + 9)
                    ],
                )
                identity.repair_signature = f"deterministic repair {number}"

            quarter_ids = re.findall(r"R4-Q\d{2}", error.message)
            if len(quarter_ids) >= 2:
                quarter = quarters[quarter_ids[1]]
                suffix = quarter.id[-2:]
                quarter.cultural_identity += f" repair {suffix}"
                quarter.shared_theme += f" repair {suffix}"
                quarter.shared_landmark += f" repair {suffix}"
                quarter.shared_conflict += f" repair {suffix}"
                quarter.shared_torque_concept += f" repair {suffix}"
                quarter.shared_particle_concept += f" repair {suffix}"
                quarter.architectural_language += f" repair {suffix}"
                quarter.street_topology += f" repair {suffix}"
                quarter.maintenance_layout += f" repair {suffix}"
                quarter.traversal_pattern += f" repair {suffix}"
                quarter.mechanical_behavior += f" repair {suffix}"
                quarter.movement_behavior += f" repair {suffix}"
                quarter.failure_pattern += f" repair {suffix}"
                number = int(suffix)
                quarter.layout_shape = [
                    number + 2,
                    number + 5,
                    number + 9,
                    number + 14,
                    number + 20,
                ]
                quarter.tags = ["repaired", f"quarter_{number}", f"identity_{number}"]
    return repaired
