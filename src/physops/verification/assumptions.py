"""
PhysOps Assumption Management
=============================

Engineering assumptions used throughout
verification activities.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Assumption:
    """
    Engineering assumption.
    """

    assumption_id: str

    title: str

    description: str

    rationale: str

    impact: str