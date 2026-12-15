"""
PhysOps Assessment-to-Compliance Integration Tests
==================================================

Verifies integration between physics-based assessment
results and requirements-driven compliance evaluation.

Scope
-----
- Battery thermal assessment
- Requirement evaluation
- Compliance aggregation
- Engineering margin calculation
- Requirement traceability
- Invalid and missing model outputs

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

import pytest

from physops.battery import (
    BatteryArchitecture,
    ThermalAssessment,
)

from physops.requirements import (
    ComparisonOperator,
    ComplianceEngine,
    Requirement,
    RequirementCategory,
    RequirementEvaluator,
    RequirementPriority,
)


@pytest.fixture
def architecture() -> BatteryArchitecture:
    """Representative synthetic battery architecture."""

    return BatteryArchitecture(
        architecture_id="BAT-ARCH-TEST-001",
        title="Liquid Cold Plate",
        cooling_strategy="Liquid",
        coolant_type="Water-Glycol",
        description="Synthetic architecture for integration testing.",
    )


@pytest.fixture
def thermal_requirements() -> list[Requirement]:
    """Controlled thermal requirements baseline."""

    return [
        Requirement(
            requirement_id="REQ-THM-001",
            title="Maximum Battery Temperature",
            category=RequirementCategory.THERMAL,
            description="Peak temperature shall not exceed 45 degC.",
            metric="peak_temperature_degc",
            operator=ComparisonOperator.LTE,
            target=45.0,
            unit="degC",
            priority=RequirementPriority.CRITICAL,
            rationale="Thermal operating limit.",
        ),
        Requirement(
            requirement_id="REQ-THM-002",
            title="Temperature Uniformity",
            category=RequirementCategory.THERMAL,
            description="Temperature spread shall not exceed 5 K.",
            metric="temperature_spread_degc",
            operator=ComparisonOperator.LTE,
            target=5.0,
            unit="K",
            priority=RequirementPriority.HIGH,
            rationale="Thermal uniformity.",
        ),
        Requirement(
            requirement_id="REQ-THM-003",
            title="Minimum Thermal Margin",
            category=RequirementCategory.THERMAL,
            description="Thermal margin shall remain at least 5 K.",
            metric="thermal_margin_degc",
            operator=ComparisonOperator.GTE,
            target=5.0,
            unit="K",
            priority=RequirementPriority.CRITICAL,
            rationale="Engineering operating margin.",
        ),
    ]


def evaluate_architecture(
    architecture: BatteryArchitecture,
    requirements: list[Requirement],
    ambient_temperature_degc: float,
    heat_load_w: float,
    heat_rejection_capability_w: float,
):
    """Execute the assessment-to-compliance workflow."""

    thermal_result = ThermalAssessment().evaluate(
        architecture=architecture,
        ambient_temperature_degc=ambient_temperature_degc,
        heat_load_w=heat_load_w,
        heat_rejection_capability_w=heat_rejection_capability_w,
    )

    model_outputs = {
        "peak_temperature_degc":
            thermal_result.peak_temperature_degc,
        "temperature_spread_degc":
            thermal_result.temperature_spread_degc,
        "thermal_margin_degc":
            thermal_result.thermal_margin_degc,
    }

    evaluator = RequirementEvaluator()

    evaluations = [
        evaluator.evaluate(requirement, model_outputs)
        for requirement in requirements
    ]

    summary = ComplianceEngine.create_summary(evaluations)

    return thermal_result, evaluations, summary


def test_nominal_architecture_compliance(
    architecture: BatteryArchitecture,
    thermal_requirements: list[Requirement],
) -> None:
    """A controlled nominal case must satisfy all three requirements."""

    thermal, evaluations, summary = evaluate_architecture(
        architecture,
        thermal_requirements,
        ambient_temperature_degc=30.0,
        heat_load_w=3000.0,
        heat_rejection_capability_w=7500.0,
    )

    assert thermal.compliant

    assert summary.total_requirements == 3
    assert summary.passed_requirements == 3
    assert summary.failed_requirements == 0

    assert summary.compliance_percentage == pytest.approx(100.0)

    assert all(result.passed for result in evaluations)


def test_high_temperature_requirement_failure(
    architecture: BatteryArchitecture,
    thermal_requirements: list[Requirement],
) -> None:
    """A hot operating case must expose thermal non-compliance."""

    _, evaluations, summary = evaluate_architecture(
        architecture,
        thermal_requirements,
        ambient_temperature_degc=45.0,
        heat_load_w=6000.0,
        heat_rejection_capability_w=7500.0,
    )

    assert summary.failed_requirements >= 1

    assert summary.compliance_percentage < 100.0

    failed_ids = {
        result.requirement_id
        for result in evaluations
        if not result.passed
    }

    assert "REQ-THM-003" in failed_ids


def test_requirement_identifiers_preserved(
    architecture: BatteryArchitecture,
    thermal_requirements: list[Requirement],
) -> None:
    """Evaluation results must preserve requirement identifiers."""

    _, evaluations, _ = evaluate_architecture(
        architecture,
        thermal_requirements,
        30.0,
        3000.0,
        7500.0,
    )

    expected_ids = {
        requirement.requirement_id
        for requirement in thermal_requirements
    }

    actual_ids = {
        result.requirement_id
        for result in evaluations
    }

    assert actual_ids == expected_ids


def test_engineering_margin_consistency(
    architecture: BatteryArchitecture,
    thermal_requirements: list[Requirement],
) -> None:
    """Thermal margin must agree with the defined temperature limit."""

    thermal, _, _ = evaluate_architecture(
        architecture,
        thermal_requirements,
        30.0,
        3000.0,
        7500.0,
    )

    expected_margin = 45.0 - thermal.peak_temperature_degc

    assert thermal.thermal_margin_degc == pytest.approx(
        expected_margin,
        abs=0.02,
    )


def test_missing_model_metric_rejected(
    thermal_requirements: list[Requirement],
) -> None:
    """Missing required model outputs must not silently pass."""

    evaluator = RequirementEvaluator()

    incomplete_outputs = {
        "peak_temperature_degc": 35.0,
    }

    with pytest.raises(Exception):
        evaluator.evaluate(
            thermal_requirements[1],
            incomplete_outputs,
        )


def test_compliance_statistics_consistency(
    architecture: BatteryArchitecture,
    thermal_requirements: list[Requirement],
) -> None:
    """Compliance totals must reconcile with individual evaluations."""

    _, evaluations, summary = evaluate_architecture(
        architecture,
        thermal_requirements,
        35.0,
        5000.0,
        7500.0,
    )

    actual_passed = sum(result.passed for result in evaluations)

    assert summary.passed_requirements == actual_passed

    assert (
        summary.passed_requirements
        + summary.failed_requirements
        == summary.total_requirements
    )

    assert 0.0 <= summary.compliance_percentage <= 100.0