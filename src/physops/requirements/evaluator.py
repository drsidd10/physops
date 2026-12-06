"""
PhysOps Requirement Evaluator
=============================

Evaluates engineering requirements
against model outputs.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from physops.requirements.schema import (
    ComparisonOperator,
    Requirement,
)


@dataclass(frozen=True, slots=True)
class EvaluationResult:
    """
    Requirement evaluation result.
    """

    requirement_id: str

    metric: str

    actual_value: Any

    target_value: Any

    operator: str

    passed: bool

    margin: float | None


class RequirementEvaluationError(Exception):
    """
    Raised when evaluation fails.
    """


class RequirementEvaluator:
    """
    Requirement evaluation engine.
    """

    def evaluate(
        self,
        requirement: Requirement,
        model_outputs: dict[str, Any],
    ) -> EvaluationResult:

        if requirement.metric not in model_outputs:
            raise RequirementEvaluationError(
                f"Metric '{requirement.metric}' "
                f"not found in model outputs."
            )

        actual = model_outputs[
            requirement.metric
        ]

        target = requirement.target

        passed = self._evaluate(
            actual,
            target,
            requirement.operator,
        )

        margin = self._margin(
            actual,
            target,
            requirement.operator,
        )

        return EvaluationResult(
            requirement_id=requirement.requirement_id,
            metric=requirement.metric,
            actual_value=actual,
            target_value=target,
            operator=requirement.operator.value,
            passed=passed,
            margin=margin,
        )

    @staticmethod
    def _evaluate(
        actual: Any,
        target: Any,
        operator: ComparisonOperator,
    ) -> bool:

        if operator == ComparisonOperator.LT:
            return actual < target

        if operator == ComparisonOperator.LTE:
            return actual <= target

        if operator == ComparisonOperator.GT:
            return actual > target

        if operator == ComparisonOperator.GTE:
            return actual >= target

        if operator == ComparisonOperator.EQ:
            return actual == target

        if operator == ComparisonOperator.NE:
            return actual != target

        raise RequirementEvaluationError(
            f"Unsupported operator: {operator}"
        )

    @staticmethod
    def _margin(
        actual: Any,
        target: Any,
        operator: ComparisonOperator,
    ) -> float | None:

        if isinstance(actual, bool):
            return None

        if isinstance(target, bool):
            return None

        if operator in (
            ComparisonOperator.LT,
            ComparisonOperator.LTE,
        ):
            return float(target) - float(actual)

        if operator in (
            ComparisonOperator.GT,
            ComparisonOperator.GTE,
        ):
            return float(actual) - float(target)

        return None

def evaluate_many(
    self,
    requirements: list[Requirement],
    model_outputs: dict[str, Any],
) -> list[EvaluationResult]:
    """
    Evaluate multiple requirements.
    """

    return [
        self.evaluate(
            requirement,
            model_outputs,
        )
        for requirement in requirements
    ]