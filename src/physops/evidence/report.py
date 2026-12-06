"""
PhysOps Engineering Report
==========================

Engineering evidence report supporting
architecture trade studies.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class EngineeringReport:
    """
    Engineering report metadata.
    """

    report_id: str

    title: str

    study_id: str

    revision: str

    generated_at: datetime

    author: str