"""
PhysOps Compute Die Definitions
===============================

Defines compute die parameters used by
cooling architecture assessments.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ComputeDie:
    """
    Compute die representation.
    """

    die_id: str

    title: str

    area_mm2: float

    power_w: float

    max_junction_temperature_degc: float

    def __post_init__(self) -> None:

        if self.area_mm2 <= 0.0:
            raise ValueError(
                "area_mm2 must be positive."
            )

        if self.power_w <= 0.0:
            raise ValueError(
                "power_w must be positive."
            )

    @property
    def power_density_w_per_mm2(
        self,
    ) -> float:

        return (
            self.power_w
            / self.area_mm2
        )