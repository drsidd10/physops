"""
PhysOps Compliance Matrix
=========================

Provides a traceable record of
requirement compliance.

Author:
    Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ComplianceMatrix:
    """
    Requirement-compliance matrix.
    """

    study_id: str

    total_requirements: int

    passed_requirements: int

    failed_requirements: int

    compliance_percentage: float