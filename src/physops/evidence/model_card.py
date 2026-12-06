"""
PhysOps Model Card
==================

Documents model assumptions,
limitations and verification evidence.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ModelCard:
    """
    Engineering model card.
    """

    model_id: str

    title: str

    version: str

    description: str

    assumptions: list[str]

    limitations: list[str]

    verification_status: str