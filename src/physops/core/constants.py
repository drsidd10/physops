"""
PhysOps Core Constants
======================

Shared constants used across the PhysOps platform.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

PHYSOPS_NAME = "PhysOps"

PHYSOPS_VERSION = "0.1.0"

DECISION_ASSURANCE_WORKFLOW = (
    "requirements",
    "physics_models",
    "verification",
    "uncertainty",
    "trade_study",
    "decision",
)

SUPPORTED_DOMAINS = (
    "battery",
    "compute_cooling",
)

DEFAULT_FLOAT_TOLERANCE = 1.0e-6

DEFAULT_RELATIVE_TOLERANCE = 1.0e-3

DEFAULT_CONFIDENCE_LEVEL = 0.95

DEFAULT_MONTE_CARLO_SAMPLES = 1000

DEFAULT_RANDOM_SEED = 42

PASS = "PASS"

FAIL = "FAIL"

NOT_EVALUATED = "NOT_EVALUATED"

SEVERITY_LEVELS = (
    "Critical",
    "High",
    "Medium",
    "Low",
)