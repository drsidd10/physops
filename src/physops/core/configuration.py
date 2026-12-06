"""
PhysOps Configuration
=====================

Common configuration objects used across
studies, reports and decision workflows.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from physops.core.constants import (
    DEFAULT_CONFIDENCE_LEVEL,
    DEFAULT_MONTE_CARLO_SAMPLES,
    DEFAULT_RANDOM_SEED,
)


@dataclass(slots=True)
class StudyConfiguration:
    """
    Common study configuration.
    """

    study_id: str

    study_name: str

    domain: str

    requirements_file: Path

    confidence_level: float = (
        DEFAULT_CONFIDENCE_LEVEL
    )

    monte_carlo_samples: int = (
        DEFAULT_MONTE_CARLO_SAMPLES
    )

    random_seed: int = (
        DEFAULT_RANDOM_SEED
    )


@dataclass(slots=True)
class ReportConfiguration:
    """
    Report generation settings.
    """

    output_directory: Path

    generate_traceability: bool = True

    generate_compliance: bool = True

    generate_uncertainty_report: bool = True

    generate_decision_record: bool = True