"""
PhysOps Coolant Definitions
===========================

Coolant definitions supporting
compute-cooling trade studies.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Coolant:
    """
    Coolant definition.
    """

    coolant_id: str

    title: str

    density_kg_per_m3: float

    specific_heat_j_per_kgk: float

    conductivity_w_per_mk: float

    cost_index: float

    def __post_init__(self) -> None:

        if self.density_kg_per_m3 <= 0:
            raise ValueError(
                "density_kg_per_m3 "
                "must be positive."
            )

        if self.specific_heat_j_per_kgk <= 0:
            raise ValueError(
                "specific_heat_j_per_kgk "
                "must be positive."
            )

        if self.conductivity_w_per_mk <= 0:
            raise ValueError(
                "conductivity_w_per_mk "
                "must be positive."
            )