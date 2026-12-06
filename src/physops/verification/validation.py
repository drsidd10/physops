"""
PhysOps Validation Evidence
===========================

Validation records supporting confidence
in engineering models and recommendations.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ValidationResult:
    """
    Validation assessment.
    """

    validation_id: str

    title: str

    reference_source: str

    metric: str

    model_value: float

    reference_value: float

    difference_pct: float

    passed: bool