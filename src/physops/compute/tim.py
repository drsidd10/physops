"""
PhysOps Thermal Interface Materials
===================================

Thermal interface material definitions.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ThermalInterfaceMaterial:
    """
    Thermal interface material.
    """

    tim_id: str

    title: str

    conductivity_w_per_mk: float

    thickness_um: float

    cost_gbp: float

    def __post_init__(self) -> None:

        if self.conductivity_w_per_mk <= 0.0:
            raise ValueError(
                "conductivity_w_per_mk "
                "must be positive."
            )

        if self.thickness_um <= 0.0:
            raise ValueError(
                "thickness_um "
                "must be positive."
            )

    @property
    def thermal_resistance_index(
        self,
    ) -> float:

        return (
            self.thickness_um
            / self.conductivity_w_per_mk
        )