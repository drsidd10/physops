"""
PhysOps Battery Ageing Assessment
=================================

Relative ageing assessment supporting
architecture trade studies and engineering
decision assurance.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class AgeingAssessmentResult:
    """
    Relative ageing indicators.
    """

    ageing_index: float

    degradation_risk: str

    compliant: bool


class AgeingAssessment:
    """
    Reduced-order ageing assessment.

    Produces architecture-level indicators
    suitable for requirements evaluation.
    """

    MAX_ACCEPTABLE_AGEING_INDEX = 1.0

    def evaluate(
        self,
        average_temperature_degc: float,
        duty_factor: float,
    ) -> AgeingAssessmentResult:
        """
        Evaluate relative degradation exposure.
        """

        self._validate_inputs(
            average_temperature_degc,
            duty_factor,
        )

        ageing_index = (
            duty_factor
            * (average_temperature_degc / 25.0)
        )

        if ageing_index < 1.0:
            risk = "Low"
        elif ageing_index < 2.0:
            risk = "Medium"
        else:
            risk = "High"

        compliant = (
            ageing_index
            <= self.MAX_ACCEPTABLE_AGEING_INDEX
        )

        return AgeingAssessmentResult(
            ageing_index=round(
                ageing_index,
                3,
            ),
            degradation_risk=risk,
            compliant=compliant,
        )

    @staticmethod
    def _validate_inputs(
        average_temperature_degc: float,
        duty_factor: float,
    ) -> None:

        if average_temperature_degc < -60.0:
            raise ValueError(
                "average_temperature_degc "
                "outside supported range."
            )

        if average_temperature_degc > 120.0:
            raise ValueError(
                "average_temperature_degc "
                "outside supported range."
            )

        if duty_factor < 0.0:
            raise ValueError(
                "duty_factor cannot be negative."
            )