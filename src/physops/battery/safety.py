"""
PhysOps Battery Safety Assessment
=================================

Safety-margin assessment supporting
engineering compliance and architecture
selection.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SafetyAssessmentResult:
    """
    Safety-assessment outputs.
    """

    thermal_margin_degc: float

    compliant: bool

    risk_level: str


class SafetyAssessment:
    """
    Architecture-level safety assessment.
    """

    MINIMUM_SAFETY_MARGIN_DEGC = 5.0

    def evaluate(
        self,
        thermal_margin_degc: float,
    ) -> SafetyAssessmentResult:
        """
        Evaluate thermal safety margin.
        """

        self._validate_inputs(
            thermal_margin_degc
        )

        compliant = (
            thermal_margin_degc
            >= self.MINIMUM_SAFETY_MARGIN_DEGC
        )

        if thermal_margin_degc >= 10.0:
            risk = "Low"
        elif thermal_margin_degc >= 5.0:
            risk = "Medium"
        else:
            risk = "High"

        return SafetyAssessmentResult(
            thermal_margin_degc=
            thermal_margin_degc,
            compliant=compliant,
            risk_level=risk,
        )

    @staticmethod
    def _validate_inputs(
        thermal_margin_degc: float,
    ) -> None:

        if thermal_margin_degc < -100.0:
            raise ValueError(
                "thermal_margin_degc "
                "outside supported range."
            )

        if thermal_margin_degc > 200.0:
            raise ValueError(
                "thermal_margin_degc "
                "outside supported range."
            )