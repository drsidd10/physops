"""
PhysOps Provenance Framework
============================

Provides traceability between:

Requirements
Models
Verification Evidence
Uncertainty Analysis
Trade Studies
Engineering Decisions

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(frozen=True, slots=True)
class ProvenanceRecord:
    """
    Provenance metadata associated with
    generated engineering artefacts.
    """

    study_id: str

    study_name: str

    scenario_id: str

    model_version: str

    repository_version: str

    generated_at: datetime

    metadata: dict[str, Any] = field(
        default_factory=dict
    )


@dataclass(frozen=True, slots=True)
class AssumptionRecord:
    """
    Engineering assumption record.
    """

    assumption_id: str

    title: str

    description: str

    rationale: str


@dataclass(frozen=True, slots=True)
class DecisionRecord:
    """
    Engineering decision record.
    """

    decision_id: str

    title: str

    selected_option: str

    rationale: str

    supporting_requirements: list[str]

    supporting_evidence: list[str]

    created_at: datetime


class ProvenanceRegistry:
    """
    Registry of provenance artefacts.
    """

    def __init__(self) -> None:

        self._records: list[
            ProvenanceRecord
        ] = []

    def register(
        self,
        record: ProvenanceRecord,
    ) -> None:
        """
        Register provenance record.
        """

        self._records.append(record)

    def count(self) -> int:
        """
        Number of registered records.
        """

        return len(self._records)

def records(
    self,
) -> list[ProvenanceRecord]:
    """
    Retrieve all provenance records.
    """

    return list(self._records)