"""
PhysOps Cold Plate Definitions
==============================

Cold-plate definitions used by compute
cooling architectures.

Author:
    DrSiddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ColdPlate:
    """
    Cold plate definition.
    """

    coldplate_id: str

    title: str

    heat_rejection_capability_w: float

    pressure_drop_kpa: float

    mass_kg: float

    cost_gbp: float

    def __post_init__(self) -> None:

        if self.heat_rejection_capability_w <= 0:
            raise ValueError(
                "heat_rejection_capability_w "
                "must be positive."
            )

        if self.pressure_drop_kpa < 0:
            raise ValueError(
                "pressure_drop_kpa "
                "cannot be negative."
            )

        if self.mass_kg < 0:
            raise ValueError(
                "mass_kg cannot be negative."
            )