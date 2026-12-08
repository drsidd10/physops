"""
PhysOps Compute Cost Assessment
===============================

Cost assessment supporting architecture
trade studies and engineering decisions.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass

from physops.compute.coldplate import (
    ColdPlate,
)
from physops.compute.coolant import (
    Coolant,
)


@dataclass(frozen=True, slots=True)
class CostAssessmentResult:
    """
    Cost-assessment outputs.
    """

    capital_cost_gbp: float

    operating_cost_index: float

    cooling_mass_kg: float

    compliant: bool


class CostAssessment:
    """
    Architecture-level cost assessment.
    """

    MAX_ACCEPTABLE_COST_GBP = 250.0

    def evaluate(
        self,
        coldplate: ColdPlate,
        coolant: Coolant,
        annual_energy_kwh: float,
    ) -> CostAssessmentResult:

        self._validate_inputs(
            annual_energy_kwh
        )

        capital_cost = (
            coldplate.cost_gbp
            * coolant.cost_index
        )

        operating_cost_index = (
            annual_energy_kwh
            / 1000.0
        )

        compliant = (
            capital_cost
            <= self.MAX_ACCEPTABLE_COST_GBP
        )

        return CostAssessmentResult(
            capital_cost_gbp=
            round(capital_cost, 2),

            operating_cost_index=
            round(
                operating_cost_index,
                2,
            ),

            cooling_mass_kg=
            round(
                coldplate.mass_kg,
                2,
            ),

            compliant=compliant,
        )

    @staticmethod
    def _validate_inputs(
        annual_energy_kwh: float,
    ) -> None:

        if annual_energy_kwh < 0:
            raise ValueError(
                "annual_energy_kwh "
                "cannot be negative."
            )