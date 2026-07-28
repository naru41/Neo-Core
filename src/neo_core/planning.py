from __future__ import annotations

import re

from .models import PlanningRequirements


def parse_requirements(prompt: str, default_seed: int = 42) -> PlanningRequirements:
    text = prompt.lower()

    def number(pattern: str, default: int | float) -> int | float:
        match = re.search(pattern, text)
        return type(default)(match.group(1)) if match else default

    ring = int(number(r"ring\s*(\d+)", 4))
    if ring != 4:
        raise ValueError("Phase 0-6 supports Ring 4 only")
    return PlanningRequirements(
        sector_count=number(r"(\d+)(?:[\s-]+prototype)?[\s-]+sectors?", 8),
        spine_count=number(r"(\d+)[\s-]+(?:radial\s+)?spines?", 2),
        torque_budget=number(r"torque\s*(?:budget)?\s*(?:<=|≤)\s*(\d+(?:\.\d+)?)", 600.0),
        seed=number(r"seed\s*(?:=|:)?\s*(-?\d+)", default_seed),
    )


def require_prototype_scope(requirements: PlanningRequirements) -> None:
    if requirements.sector_count != 8 or requirements.spine_count != 2:
        raise ValueError("Phase 0-6 prototype requires exactly 8 sectors and 2 spines")
