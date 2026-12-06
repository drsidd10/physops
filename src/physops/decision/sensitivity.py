"""
PhysOps Sensitivity Analysis
============================

Sensitivity-analysis utilities supporting
architecture trade studies.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SensitivityResult:
    """
    Sensitivity-analysis result.
    """

    parameter: str

    baseline_value: float

    perturbed_value: float

    response_difference_pct: float