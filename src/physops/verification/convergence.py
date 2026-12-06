"""
PhysOps Convergence Assessment
==============================

Convergence evidence used to demonstrate
model stability.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ConvergenceResult:
    """
    Convergence assessment result.
    """

    study_id: str

    metric: str

    coarse_value: float

    medium_value: float

    fine_value: float

    converged: bool