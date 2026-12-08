"""
PhysOps Compute Architecture
============================

Compute cooling architecture definitions
and architecture-level assessment results.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ComputeArchitecture:
    """
    Compute cooling architecture candidate.
    """

    architecture_id: str

    title: str

    cooling_strategy: str

    coolant_name: str

    description: str


@dataclass(frozen=True, slots=True)
class ComputeArchitectureResult:
    """
    Aggregated compute architecture result.

    This object is intended to feed:

    - Requirements
    - Compliance
    - Trade Studies
    - Evidence
    - Decision Records
    """

    architecture: ComputeArchitecture

    junction_temperature_degc: float

    thermal_resistance_kw: float

    thermal_margin_degc: float

    cooling_cost_gbp: float

    cooling_mass_kg: float

    safety_compliant: bool

    overall_compliant: bool


class ComputeArchitectureAssessment:
    """
    Architecture-level compliance utilities.
    """

    @staticmethod
    def determine_overall_compliance(
        thermal_compliant: bool,
        cost_compliant: bool,
        safety_compliant: bool,
    ) -> bool:

        return (
            thermal_compliant
            and cost_compliant
            and safety_compliant
        )