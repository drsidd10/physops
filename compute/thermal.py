"""
PhysOps Compute Thermal Assessment
==================================

Architecture-level compute cooling
assessment supporting decision assurance.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass

from physops.compute.architecture import (
    ComputeArchitecture,
)
from physops.compute.coldplate import (
    ColdPlate,
)
from physops.compute.coolant import (
    Coolant,
)
from physops.compute.die import (
    ComputeDie,
)
from physops.compute.tim import (
    ThermalInterfaceMaterial,
)


@dataclass(frozen=True, slots=True)
class ThermalAssessmentResult:
    """
    Compute cooling thermal result.
    """

    junction_temperature_degc: float

    thermal_resistance_kw: float

    thermal_margin_degc: float

    compliant: bool


class ThermalAssessment:
    """
    Reduced-order compute cooling
    thermal assessment.
    """

    def evaluate(
        self,
        architecture: ComputeArchitecture,
        die: ComputeDie,
        tim: ThermalInterfaceMaterial,
        coldplate: ColdPlate,
        coolant: Coolant,
        ambient_temperature_degc: float,
    ) -> ThermalAssessmentResult:
        """
        Evaluate architecture thermal performance.
        """

        self._validate_inputs(
            ambient_temperature_degc
        )

        coolant_factor = (
            coolant.conductivity_w_per_mk
            / 0.6
        )

        tim_factor = max(
            tim.conductivity_w_per_mk,
            1.0,
        )

        thermal_resistance = (
            0.05
            + (tim.thickness_um / 1e4)
            / tim_factor
            + (
                die.power_w
                / coldplate.heat_rejection_capability_w
            )
            * 0.02
        ) / coolant_factor

        junction_temperature = (
            ambient_temperature_degc
            + die.power_w
            * thermal_resistance
        )

        margin = (
            die.max_junction_temperature_degc
            - junction_temperature
        )

        compliant = margin >= 0.0

        return ThermalAssessmentResult(
            junction_temperature_degc=
            round(junction_temperature, 2),

            thermal_resistance_kw=
            round(thermal_resistance, 4),

            thermal_margin_degc=
            round(margin, 2),

            compliant=compliant,
        )

    @staticmethod
    def _validate_inputs(
        ambient_temperature_degc: float,
    ) -> None:

        if ambient_temperature_degc < -60:
            raise ValueError(
                "ambient_temperature_degc "
                "outside supported range."
            )

        if ambient_temperature_degc > 85:
            raise ValueError(
                "ambient_temperature_degc "
                "outside supported range."
            )