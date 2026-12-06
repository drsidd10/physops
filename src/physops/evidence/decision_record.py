"""
PhysOps Decision Record
=======================

Traceable engineering decision evidence.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class DecisionRecordEvidence:
    """
    Engineering decision record.
    """

    decision_id: str

    title: str

    selected_option: str

    rationale: str

    supporting_requirements: list[str]

    supporting_studies: list[str]

    supporting_reports: list[str]

    generated_at: datetime