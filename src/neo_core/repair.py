from __future__ import annotations

import re

from .models import CitySpec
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
                identity.mechanical_signature = f"repaired mechanism cycle {number}"
                identity.particle_signature = f"repaired Particle phase {number}"
                identity.local_hazard = f"repaired local hazard {number}"
                identity.security_style = f"repaired security pattern {number}"
                identity.primary_gameplay_route = f"repaired traversal loop {number}"
                identity.failure_signature = f"repaired failure cascade {number}"
                identity.repair_signature = f"deterministic repair {number}"

            quarter_ids = re.findall(r"R4-Q\d{2}", error.message)
            if len(quarter_ids) >= 2:
                quarter = quarters[quarter_ids[1]]
                suffix = quarter.id[-2:]
                quarter.shared_theme += f" repair {suffix}"
                quarter.shared_landmark += f" repair {suffix}"
                quarter.shared_conflict += f" repair {suffix}"
                quarter.shared_torque_concept += f" repair {suffix}"
                quarter.shared_particle_concept += f" repair {suffix}"
    return repaired
