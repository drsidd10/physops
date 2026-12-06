"""
PhysOps Decision Constraints
============================

Constraint definitions for architecture
screening and feasibility assessment.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ConstraintOperator(str, Enum):
    """
    Constraint operators.
    """

    LT = "<"
    LTE = "<="
    GT = ">"
    GTE = ">="
    EQ = "=="


@dataclass(frozen=True, slots=True)
class Constraint:
    """
    Engineering decision constraint.
    """

    constraint_id: str

    title: str

    metric: str

    operator: ConstraintOperator

    target: float

    unit: str