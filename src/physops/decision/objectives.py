"""
PhysOps Decision Objectives
===========================

Defines optimisation objectives used
during architecture evaluation.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ObjectiveDirection(str, Enum):
    """
    Objective optimisation direction.
    """

    MINIMISE = "minimise"
    MAXIMISE = "maximise"


@dataclass(frozen=True, slots=True)
class Objective:
    """
    Decision objective.
    """

    objective_id: str

    title: str

    metric: str

    direction: ObjectiveDirection

    weight: float = 1.0