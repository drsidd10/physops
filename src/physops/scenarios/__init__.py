"""
PhysOps Scenarios Package
=========================

Scenario definitions used throughout
PhysOps architecture trade studies.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from physops.scenarios.scenario import (
    Scenario,
    ScenarioSet,
)

from physops.scenarios.operating_conditions import (
    OperatingCondition,
    BatteryOperatingCondition,
    ComputeOperatingCondition,
)

from physops.scenarios.fault_cases import (
    FaultSeverity,
    FaultCase,
    BatteryFaultCase,
    ComputeFaultCase,
)

__all__ = [
    "Scenario",
    "ScenarioSet",
    "OperatingCondition",
    "BatteryOperatingCondition",
    "ComputeOperatingCondition",
    "FaultSeverity",
    "FaultCase",
    "BatteryFaultCase",
    "ComputeFaultCase",
]