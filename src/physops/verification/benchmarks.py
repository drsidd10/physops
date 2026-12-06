"""
PhysOps Benchmark Verification
==============================

Benchmark verification results used to
support confidence in engineering models.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class BenchmarkResult:
    """
    Benchmark comparison result.
    """

    benchmark_id: str

    title: str

    reference_value: float

    model_value: float

    absolute_error: float

    relative_error_pct: float

    passed: bool