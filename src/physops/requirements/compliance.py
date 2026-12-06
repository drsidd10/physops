"""
PhysOps Compliance Engine
=========================

Aggregates requirement evaluations into
compliance assessments.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass

from physops.requirements.evaluator import (
    EvaluationResult,
)


@dataclass(frozen=True, slots=True)
class ComplianceSummary:
    """
    Compliance summary.
    """

    total_requirements: int

    passed_requirements: int

    failed_requirements: int

    compliance_percentage: float


class ComplianceEngine:
    """
    Compliance assessment engine.
    """

    @staticmethod
    def create_summary(
        results: list[EvaluationResult],
    ) -> ComplianceSummary:

        total = len(results)

        passed = sum(
            result.passed
            for result in results
        )

        failed = total - passed

        percentage = (
            100.0 * passed / total
            if total > 0
            else 0.0
        )

        return ComplianceSummary(
            total_requirements=total,
            passed_requirements=passed,
            failed_requirements=failed,
            compliance_percentage=percentage,
        )

        @staticmethod
        def failed_requirements(
        results: list[EvaluationResult],
    ) -> list[EvaluationResult]:
         """
        Return failed evaluations.
        """

        return [
            result
            for result in results
            if not result.passed
        ]

    @staticmethod
    def passed_requirements(
        results: list[EvaluationResult],
    ) -> list[EvaluationResult]:
        """
        Return passed evaluations.
        """

        return [
            result
            for result in results
            if result.passed
        ]