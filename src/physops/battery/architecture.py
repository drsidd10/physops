"""
PhysOps Battery Architecture
============================

Battery-system architecture definitions and
aggregated architecture assessment results.

The architecture layer provides the bridge
between individual engineering assessments
and decision assurance.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class BatteryArchitecture:
    """
    Battery architecture candidate.
    """

    architecture_id: str

    title: str

    cooling_strategy: str

    coolant_type: str

    description: str


@dataclass(frozen=True, slots=True)
class BatteryArchitectureResult:
    """
    Consolidated architecture assessment.

    This object eventually feeds:

    - Requirements
    - Compliance
    - Trade Studies
    - Evidence
    - Decision Records
    """

    architecture: BatteryArchitecture

    peak_temperature_degc: float

    temperature_spread_degc: float

    thermal_margin_degc: float

    ageing_index: float

    safety_compliant: bool

    cooling_cost_gbp: float

    overall_compliant: bool


class BatteryArchitectureAssessment:
    """
    Utility methods supporting architecture
    assessment decisions.
    """

    @staticmethod
    def determine_overall_compliance(
        thermal_compliant: bool,
        safety_compliant: bool,
        ageing_compliant: bool,
    ) -> bool:

        return (
            thermal_compliant
            and safety_compliant
            and ageing_compliant
        )