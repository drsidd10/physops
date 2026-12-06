"""
PhysOps Uncertainty Analysis
============================

Supports uncertainty-aware engineering
decision making.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class UncertaintyResult:
    """
    Uncertainty-analysis result.
    """

    metric: str

    mean: float

    standard_deviation: float

    p05: float

    p50: float

    p95: float