"""
PhysOps Battery Thermal Assessment
==================================

Reduced-order thermal assessment supporting
architecture trade studies.

This is intentionally lightweight and
decision-oriented rather than CFD-oriented.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass

from physops.battery.architecture import (
    BatteryArchitecture,
)


@dataclass(frozen=True, slots=True)
class ThermalAssessmentResult:
    """
    Battery thermal assessment outputs.
    """

    peak_temperature_degc: float

    temperature_spread_degc: float

    thermal_margin_degc: float

    compliant: bool


class ThermalAssessment:
    """
    Thermal architecture assessment.

    Designed to support:
    - Requirement assessment
    - Trade studies
    - Decision assurance
    """

    MAX_ALLOWABLE_TEMPERATURE_DEGC = 45.0

    def evaluate(
        self,
        architecture: BatteryArchitecture,
        ambient_temperature_degc: float,
        heat_load_w: float,
        heat_rejection_capability_w: float,
    ) -> ThermalAssessmentResult:
        """
        Evaluate thermal performance.

        Parameters
        ----------
        architecture
            Candidate architecture.

        ambient_temperature_degc
            Ambient temperature.

        heat_load_w
            Generated thermal load.

        heat_rejection_capability_w
            Cooling-system heat rejection capacity.
        """

        self._validate_inputs(
            ambient_temperature_degc,
            heat_load_w,
            heat_rejection_capability_w,
        )

        thermal_ratio = (
            heat_load_w
            / heat_rejection_capability_w
        )

        peak_temperature = (
            ambient_temperature_degc
            + (thermal_ratio * 10.0)
        )

        spread = thermal_ratio * 5.0

        margin = (
            self.MAX_ALLOWABLE_TEMPERATURE_DEGC
            - peak_temperature
        )

        compliant = margin >= 0.0

        return ThermalAssessmentResult(
            peak_temperature_degc=round(
                peak_temperature,
                2,
            ),
            temperature_spread_degc=round(
                spread,
                2,
            ),
            thermal_margin_degc=round(
                margin,
                2,
            ),
            compliant=compliant,
        )

    @staticmethod
    def _validate_inputs(
        ambient_temperature_degc: float,
        heat_load_w: float,
        heat_rejection_capability_w: float,
    ) -> None:

        if ambient_temperature_degc < -60.0:
            raise ValueError(
                "ambient_temperature_degc "
                "outside supported range."
            )

        if heat_load_w <= 0.0:
            raise ValueError(
                "heat_load_w must be positive."
            )

        if heat_rejection_capability_w <= 0.0:
            raise ValueError(
                "heat_rejection_capability_w "
                "must be positive."
            )