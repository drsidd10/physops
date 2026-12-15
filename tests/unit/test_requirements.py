"""
PhysOps Requirements Unit Tests
===============================

Verifies requirement definitions, comparison operators,
engineering margins, compliance assessment and
requirements-to-evidence traceability.

Scope
-----
- Requirement definitions
- Comparison operators
- Numerical compliance margins
- Boolean requirements
- Missing model outputs
- Requirement collections
- Batch evaluation
- Compliance summaries
- Traceability records

These tests verify the existing in-memory requirements
API. YAML ingestion requires separate integration tests.

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest

from physops.requirements import (
    Requirement,
    RequirementCategory,
    RequirementPriority,
    ComparisonOperator,
    RequirementSet,
    RequirementEvaluator,
    ComplianceEngine,
    EvidenceLink,
    DecisionLink,
    TraceabilityRecord,
    TraceabilityRegistry,
)


@pytest.fixture
def thermal_requirement():
    """Provide a controlled thermal requirement."""

    return Requirement(
        requirement_id="REQ-THM-001",
        title="Maximum Operating Temperature",
        category=RequirementCategory.THERMAL,
        description="Temperature shall not exceed 45 degC.",
        metric="peak_temperature_degc",
        operator=ComparisonOperator.LTE,
        target=45.0,
        unit="degC",
        priority=RequirementPriority.CRITICAL,
        rationale="Thermal operating constraint.",
    )


def evaluate_requirements(requirements, model_outputs):
    """Evaluate requirements using the existing single-item API."""

    evaluator = RequirementEvaluator()

    return [
        evaluator.evaluate(requirement, model_outputs)
        for requirement in requirements
    ]


def test_requirement_contract(thermal_requirement):
    """Verify canonical requirement fields."""

    assert thermal_requirement.requirement_id == "REQ-THM-001"
    assert thermal_requirement.category == RequirementCategory.THERMAL
    assert thermal_requirement.priority == RequirementPriority.CRITICAL
    assert thermal_requirement.operator == ComparisonOperator.LTE
    assert thermal_requirement.target == pytest.approx(45.0)


@pytest.mark.parametrize(
    "operator,actual,target,expected",
    [
        (ComparisonOperator.LT, 40.0, 45.0, True),
        (ComparisonOperator.LT, 45.0, 45.0, False),
        (ComparisonOperator.LTE, 45.0, 45.0, True),
        (ComparisonOperator.GT, 6.0, 5.0, True),
        (ComparisonOperator.GT, 5.0, 5.0, False),
        (ComparisonOperator.GTE, 5.0, 5.0, True),
        (ComparisonOperator.EQ, True, True, True),
        (ComparisonOperator.EQ, False, True, False),
        (ComparisonOperator.NE, False, True, True),
    ],
)
def test_comparison_operators(
    operator,
    actual,
    target,
    expected,
):
    """Verify numerical and Boolean comparison operators."""

    requirement = Requirement(
        requirement_id="REQ-TEST-001",
        title="Comparison Operator Test",
        category=RequirementCategory.VERIFICATION,
        description="Synthetic comparison requirement.",
        metric="test_metric",
        operator=operator,
        target=target,
        unit="-",
        priority=RequirementPriority.HIGH,
        rationale="Operator verification.",
    )

    result = RequirementEvaluator().evaluate(
        requirement,
        {"test_metric": actual},
    )

    assert result.passed is expected
    assert result.requirement_id == "REQ-TEST-001"


@pytest.mark.parametrize(
    "operator,actual,target,expected_margin",
    [
        (ComparisonOperator.LTE, 40.0, 45.0, 5.0),
        (ComparisonOperator.LTE, 50.0, 45.0, -5.0),
        (ComparisonOperator.GTE, 7.0, 5.0, 2.0),
        (ComparisonOperator.GTE, 3.0, 5.0, -2.0),
    ],
)
def test_numeric_compliance_margin(
    operator,
    actual,
    target,
    expected_margin,
):
    """Verify engineering compliance-margin calculations."""

    requirement = Requirement(
        requirement_id="REQ-MRG-001",
        title="Engineering Margin",
        category=RequirementCategory.THERMAL,
        description="Synthetic margin requirement.",
        metric="margin_metric",
        operator=operator,
        target=target,
        unit="degC",
        priority=RequirementPriority.CRITICAL,
        rationale="Margin verification.",
    )

    result = RequirementEvaluator().evaluate(
        requirement,
        {"margin_metric": actual},
    )

    assert result.margin == pytest.approx(expected_margin)


def test_boolean_requirement_has_no_numeric_margin():
    """Boolean compliance must not produce a numerical margin."""

    requirement = Requirement(
        requirement_id="REQ-VER-001",
        title="Verification Completed",
        category=RequirementCategory.VERIFICATION,
        description="Verification status shall be true.",
        metric="verification_completed",
        operator=ComparisonOperator.EQ,
        target=True,
        unit="-",
        priority=RequirementPriority.CRITICAL,
        rationale="Verification evidence.",
    )

    result = RequirementEvaluator().evaluate(
        requirement,
        {"verification_completed": True},
    )

    assert result.passed is True
    assert result.margin is None


def test_missing_model_metric_rejected(thermal_requirement):
    """Missing model outputs must not silently pass."""

    with pytest.raises(Exception, match="peak_temperature_degc"):
        RequirementEvaluator().evaluate(
            thermal_requirement,
            {},
        )


def test_requirement_set_contract(thermal_requirement):
    """Verify requirement collection and identifier preservation."""

    requirement_set = RequirementSet(
        name="Battery Thermal Requirements",
        requirements=[thermal_requirement],
    )

    assert len(requirement_set.requirements) == 1

    requirement_ids = [
        requirement.requirement_id
        for requirement in requirement_set.requirements
    ]

    assert requirement_ids == ["REQ-THM-001"]


@pytest.fixture
def compliance_requirements():
    """Provide a controlled two-requirement compliance baseline."""

    return [
        Requirement(
            requirement_id="REQ-001",
            title="Maximum Temperature",
            category=RequirementCategory.THERMAL,
            description="Temperature shall remain below the limit.",
            metric="temperature",
            operator=ComparisonOperator.LTE,
            target=45.0,
            unit="degC",
            priority=RequirementPriority.CRITICAL,
            rationale="Thermal protection.",
        ),
        Requirement(
            requirement_id="REQ-002",
            title="Minimum Thermal Margin",
            category=RequirementCategory.THERMAL,
            description="Thermal margin shall meet the minimum.",
            metric="margin",
            operator=ComparisonOperator.GTE,
            target=5.0,
            unit="degC",
            priority=RequirementPriority.CRITICAL,
            rationale="Operating margin.",
        ),
    ]


@pytest.fixture
def compliance_outputs():
    """Provide synthetic model outputs with one failed requirement."""

    return {
        "temperature": 40.0,
        "margin": 3.0,
    }


def test_batch_requirement_evaluation(
    compliance_requirements,
    compliance_outputs,
):
    """Verify evaluation of multiple requirements."""

    results = evaluate_requirements(
        compliance_requirements,
        compliance_outputs,
    )

    assert len(results) == 2

    assert results[0].requirement_id == "REQ-001"
    assert results[1].requirement_id == "REQ-002"

    assert results[0].passed is True
    assert results[1].passed is False


def test_compliance_summary(
    compliance_requirements,
    compliance_outputs,
):
    """Verify compliance aggregation and percentage calculation."""

    results = evaluate_requirements(
        compliance_requirements,
        compliance_outputs,
    )

    summary = ComplianceEngine.create_summary(results)

    assert summary.total_requirements == 2
    assert summary.passed_requirements == 1
    assert summary.failed_requirements == 1

    assert summary.compliance_percentage == pytest.approx(
        50.0
    )


def test_empty_compliance_summary():
    """An empty evaluation set must not report full compliance."""

    summary = ComplianceEngine.create_summary([])

    assert summary.total_requirements == 0
    assert summary.passed_requirements == 0
    assert summary.failed_requirements == 0
    assert summary.compliance_percentage == 0.0


def test_passed_and_failed_requirement_filtering(
    compliance_requirements,
    compliance_outputs,
):
    """Verify correct identification of compliant and failed items."""

    results = evaluate_requirements(
        compliance_requirements,
        compliance_outputs,
    )

    passed = [
        result
        for result in results
        if result.passed
    ]

    failed = [
        result
        for result in results
        if not result.passed
    ]

    assert len(passed) == 1
    assert len(failed) == 1

    assert passed[0].requirement_id == "REQ-001"
    assert failed[0].requirement_id == "REQ-002"


def test_compliance_summary_reconciliation(
    compliance_requirements,
    compliance_outputs,
):
    """Verify that compliance totals reconcile with evaluations."""

    results = evaluate_requirements(
        compliance_requirements,
        compliance_outputs,
    )

    summary = ComplianceEngine.create_summary(results)

    assert (
        summary.passed_requirements
        + summary.failed_requirements
        == summary.total_requirements
    )

    assert summary.total_requirements == len(results)

    assert 0.0 <= summary.compliance_percentage <= 100.0


def test_traceability_registry():
    """Verify requirement-to-evidence and decision traceability."""

    evidence = EvidenceLink(
        requirement_id="REQ-THM-001",
        evidence_id="EVD-THM-001",
        evidence_type="verification",
        description="Thermal verification evidence.",
    )

    decision = DecisionLink(
        requirement_id="REQ-THM-001",
        decision_id="DEC-BAT-001",
        rationale="Architecture selection evidence.",
    )

    record = TraceabilityRecord(
        record_id="TRC-001",
        created_at=datetime(
            2026,
            1,
            1,
            tzinfo=timezone.utc,
        ),
        requirement_id="REQ-THM-001",
        evidence_links=[evidence],
        decision_links=[decision],
    )

    registry = TraceabilityRegistry()

    registry.register(record)

    assert registry.exists("REQ-THM-001")
    assert registry.count() == 1

    retrieved = registry.get("REQ-THM-001")

    assert retrieved.record_id == "TRC-001"
    assert retrieved.requirement_id == "REQ-THM-001"

    assert (
        retrieved.evidence_links[0].evidence_id
        == "EVD-THM-001"
    )

    assert (
        retrieved.decision_links[0].decision_id
        == "DEC-BAT-001"
    )

    assert registry.records() == [record]


def test_traceability_missing_requirement():
    """Verify that unregistered requirements are not reported as linked."""

    registry = TraceabilityRegistry()

    assert registry.exists("REQ-UNKNOWN") is False
    assert registry.count() == 0
    assert registry.records() == []

    with pytest.raises(KeyError):
        registry.get("REQ-UNKNOWN")