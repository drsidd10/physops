"""
PhysOps Traceability Framework
==============================

Provides traceability between:

Requirements
Verification Evidence
Trade Studies
Engineering Decisions

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class EvidenceLink:
    """
    Requirement-to-evidence relationship.
    """

    requirement_id: str

    evidence_id: str

    evidence_type: str

    description: str


@dataclass(frozen=True, slots=True)
class DecisionLink:
    """
    Requirement-to-decision relationship.
    """

    requirement_id: str

    decision_id: str

    rationale: str


@dataclass(frozen=True, slots=True)
class TraceabilityRecord:
    """
    Traceability record.
    """

    record_id: str

    created_at: datetime

    requirement_id: str

    evidence_links: list[EvidenceLink]

    decision_links: list[DecisionLink]


class TraceabilityRegistry:
    """
    Traceability registry.
    """

    def __init__(self) -> None:

        self._records: dict[
            str,
            TraceabilityRecord,
        ] = {}

    def register(
        self,
        record: TraceabilityRecord,
    ) -> None:

        self._records[
            record.requirement_id
        ] = record

    def exists(
        self,
        requirement_id: str,
    ) -> bool:

        return (
            requirement_id
            in self._records
        )

    def get(
        self,
        requirement_id: str,
    ) -> TraceabilityRecord:

        return self._records[
            requirement_id
        ]

    def count(self) -> int:

        return len(self._records)

    def records(
      self,
      ) -> list[TraceabilityRecord]:
        """
        Retrieve all records.
        """

        return list(
            self._records.values()
        )