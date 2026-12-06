"""
PhysOps Fault Cases
===================

Fault-condition definitions used for:

- Verification
- Safety Assessment
- Uncertainty Studies
- Architecture Trade Studies

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class FaultSeverity(str, Enum):
    """
    Fault severity classification.
    """

    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


@dataclass(frozen=True, slots=True)
class FaultCase:
    """
    Generic engineering fault case.
    """

    fault_id: str

    title: str

    description: str

    severity: FaultSeverity

    expected_behaviour: str


@dataclass(frozen=True, slots=True)
class BatteryFaultCase(FaultCase):
    """
    Battery-specific fault case.
    """

    pass


@dataclass(frozen=True, slots=True)
class ComputeFaultCase(FaultCase):
    """
    Compute-specific fault case.
    """

    pass


BATTERY_COOLING_FAILURE = BatteryFaultCase(
    fault_id="FLT-BAT-001",
    title="Loss Of Cooling",
    description=(
        "Complete loss of battery cooling."
    ),
    severity=FaultSeverity.CRITICAL,
    expected_behaviour=(
        "System remains within defined "
        "safety constraints."
    ),
)

COMPUTE_LOSS_OF_FLOW = ComputeFaultCase(
    fault_id="FLT-CMP-001",
    title="Loss Of Coolant Flow",
    description=(
        "Coolant flow reduced to zero."
    ),
    severity=FaultSeverity.CRITICAL,
    expected_behaviour=(
        "Operational limit exceeded and "
        "condition reported."
    ),
)