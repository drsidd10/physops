"""
PhysOps Public API Acceptance Tests
===================================

Verifies that the published PhysOps package exposes
the expected engineering interfaces.

Scope
-----
- Package import integrity
- Public API availability
- Class accessibility
- Package version consistency
- Public export integrity

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

import importlib
import inspect

from importlib.metadata import version

import pytest


PUBLIC_PACKAGES = (
    "physops.core",
    "physops.requirements",
    "physops.scenarios",
    "physops.verification",
    "physops.decision",
    "physops.evidence",
    "physops.battery",
    "physops.compute",
)


PUBLIC_INTERFACES = {
    "physops.requirements": (
        "Requirement",
        "RequirementEvaluator",
        "ComplianceEngine",
        "TraceabilityRegistry",
    ),
    "physops.scenarios": (
        "Scenario",
        "ScenarioSet",
        "OperatingCondition",
        "FaultCase",
    ),
    "physops.verification": (
        "BenchmarkResult",
        "ConvergenceResult",
        "ValidationResult",
    ),
    "physops.decision": (
        "Objective",
        "Constraint",
        "ParetoAnalyzer",
        "RankingEngine",
    ),
    "physops.evidence": (
        "ComplianceMatrix",
        "EngineeringReport",
        "ModelCard",
        "DecisionRecordEvidence",
    ),
    "physops.battery": (
        "BatteryArchitecture",
        "ThermalAssessment",
        "AgeingAssessment",
        "SafetyAssessment",
        "CostAssessment",
    ),
    "physops.compute": (
        "ComputeArchitecture",
        "ComputeDie",
        "ThermalInterfaceMaterial",
        "ColdPlate",
        "Coolant",
    ),
}


@pytest.mark.parametrize(
    "package_name",
    PUBLIC_PACKAGES,
)
def test_public_package_import(package_name: str) -> None:
    """Every declared public package must import successfully."""

    module = importlib.import_module(package_name)

    assert module is not None
    assert module.__name__ == package_name


@pytest.mark.parametrize(
    "package_name, interfaces",
    PUBLIC_INTERFACES.items(),
)
def test_public_interfaces_available(
    package_name: str,
    interfaces: tuple[str, ...],
) -> None:
    """Required public interfaces must exist and be classes."""

    module = importlib.import_module(package_name)

    for interface_name in interfaces:

        assert hasattr(module, interface_name), (
            f"{package_name} does not expose {interface_name}"
        )

        interface = getattr(module, interface_name)

        assert inspect.isclass(interface), (
            f"{package_name}.{interface_name} is not a class"
        )


def test_package_version() -> None:
    """Package version must match the installed distribution."""

    import physops

    installed_version = version("physops")

    assert hasattr(physops, "__version__")

    assert physops.__version__ == installed_version


def test_public_api_exports() -> None:
    """Declared exports must resolve to real package attributes."""

    for package_name in PUBLIC_PACKAGES:

        module = importlib.import_module(package_name)

        exports = getattr(module, "__all__", None)

        if exports is None:
            continue

        assert len(exports) == len(set(exports)), (
            f"Duplicate exports in {package_name}"
        )

        for name in exports:

            assert hasattr(module, name), (
                f"Missing exported attribute: {package_name}.{name}"
            )