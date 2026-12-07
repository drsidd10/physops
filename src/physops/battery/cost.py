"""
PhysOps Battery Cost Assessment
===============================

Cost indicators supporting architecture
trade studies and decision assurance.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CostAssessmentResult:
    """
    Cost-assessment outputs.
    """

    cooling_cost_gbp: float

    cooling_mass_kg: float

    operating_cost_index: float

    compliant: bool


class CostAssessment:
    """
    Architecture cost assessment.
    """

    MAX_ACCEPTABLE_COST_GBP = 100.0

    def evaluate(
        self,
        component_cost_gbp: float,
        mass_kg: float,
        auxiliary_power_w: float,
    ) -> CostAssessmentResult:
        """
        Evaluate architecture cost.
        """

        self._validate_inputs(
            component_cost_gbp,
            mass_kg,
            auxiliary_power_w,
        )

        operating_cost_index = (
            auxiliary_power_w / 100.0
        )

        compliant = (
            component_cost_gbp
            <= self.MAX_ACCEPTABLE_COST_GBP
        )

        return CostAssessmentResult(
            cooling_cost_gbp=
            component_cost_gbp,

            cooling_mass_kg=
            mass_kg,

            operating_cost_index=
            round(
                operating_cost_index,
                2,
            ),

            compliant=compliant,
        )

    @staticmethod
    def _validate_inputs(
        component_cost_gbp: float,
        mass_kg: float,
        auxiliary_power_w: float,
    ) -> None:

        if component_cost_gbp < 0.0:
            raise ValueError(
                "component_cost_gbp "
                "cannot be negative."
            )

        if mass_kg < 0.0:
            raise ValueError(
                "mass_kg cannot be negative."
            )

        if auxiliary_power_w < 0.0:
            raise ValueError(
                "auxiliary_power_w "
                "cannot be negative."
            )