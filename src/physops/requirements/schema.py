"""
PhysOps Requirement Schema
==========================

Canonical requirement definitions used
throughout PhysOps.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any


class RequirementCategory(str, Enum):
    THERMAL = "Thermal"
    AGEING = "Ageing"
    SAFETY = "Safety"
    COST = "Cost"
    EFFICIENCY = "Efficiency"
    VERIFICATION = "Verification"
    UNCERTAINTY = "Uncertainty"
    DECISION = "Decision"


class RequirementPriority(str, Enum):
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class ComparisonOperator(str, Enum):
    LT = "<"
    LTE = "<="
    GT = ">"
    GTE = ">="
    EQ = "=="
    NE = "!="


@dataclass(frozen=True, slots=True)
class Requirement:
    """
    Canonical PhysOps requirement.
    """

    requirement_id: str

    title: str

    category: RequirementCategory

    description: str

    metric: str

    operator: ComparisonOperator

    target: Any

    unit: str

    priority: RequirementPriority

    rationale: str


@dataclass(frozen=True, slots=True)
class RequirementSet:
    """
    Collection of requirements.
    """

    name: str

    requirements: list[Requirement]

@property
def requirement_ids(self) -> list[str]:
    """
    Requirement identifiers.
    """

    return [
        requirement.requirement_id
        for requirement in self.requirements
    ]