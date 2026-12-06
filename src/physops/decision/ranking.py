"""
PhysOps Architecture Ranking
============================

Ranking utilities used to compare
candidate architectures.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations


class RankingEngine:
    """
    Weighted ranking engine.
    """

    @staticmethod
    def weighted_score(
        metrics: dict[str, float],
        weights: dict[str, float],
    ) -> float:
        """
        Calculate weighted score.
        """

        return sum(
            metrics[key] * weights[key]
            for key in metrics
        )