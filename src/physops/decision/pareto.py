"""
PhysOps Pareto Analysis
=======================

Utilities supporting Pareto-front
identification for architecture studies.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations


class ParetoAnalyzer:
    """
    Simple Pareto analysis utility.
    """

    @staticmethod
    def dominates(
        candidate_a: dict,
        candidate_b: dict,
    ) -> bool:
        """
        Determine whether A dominates B.

        Assumes lower is better.
        """

        metrics = candidate_a.keys()

        better_or_equal = all(
            candidate_a[m] <= candidate_b[m]
            for m in metrics
        )

        strictly_better = any(
            candidate_a[m] < candidate_b[m]
            for m in metrics
        )

        return (
            better_or_equal
            and strictly_better
        )