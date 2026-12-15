"""
PhysOps Decision Engine Unit Tests
==================================

Verifies decision objectives, constraints,
Pareto dominance, weighted ranking and
result-data contracts.

Scope
-----
- Objective definitions
- Constraint definitions
- Pareto dominance
- Multi-objective trade-offs
- Weighted ranking
- Sensitivity result structure
- Uncertainty result structure

These tests verify the existing decision-engine
interfaces and numerical behaviour.

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

import pytest

from physops.decision import (
    Objective,
    ObjectiveDirection,
    Constraint,
    ConstraintOperator,
    ParetoAnalyzer,
    RankingEngine,
    SensitivityResult,
    UncertaintyResult,
)


def test_objective_contract():
    objective = Objective(
        objective_id="OBJ-001",
        title="Minimise Cooling Cost",
        metric="cooling_cost_gbp",
        direction=ObjectiveDirection.MINIMISE,
        weight=0.4,
    )

    assert objective.objective_id == "OBJ-001"
    assert objective.metric == "cooling_cost_gbp"
    assert objective.direction == ObjectiveDirection.MINIMISE
    assert objective.weight == pytest.approx(0.4)


def test_maximisation_objective():
    objective = Objective(
        objective_id="OBJ-002",
        title="Maximise Thermal Margin",
        metric="thermal_margin_degc",
        direction=ObjectiveDirection.MAXIMISE,
        weight=0.6,
    )

    assert objective.direction == ObjectiveDirection.MAXIMISE
    assert objective.weight == pytest.approx(0.6)


def test_constraint_contract():
    constraint = Constraint(
        constraint_id="CON-001",
        title="Maximum Junction Temperature",
        metric="junction_temperature_degc",
        operator=ConstraintOperator.LTE,
        target=85.0,
        unit="degC",
    )

    assert constraint.constraint_id == "CON-001"
    assert constraint.operator == ConstraintOperator.LTE
    assert constraint.target == pytest.approx(85.0)


def test_minimum_margin_constraint():
    constraint = Constraint(
        constraint_id="CON-002",
        title="Minimum Thermal Margin",
        metric="thermal_margin_degc",
        operator=ConstraintOperator.GTE,
        target=5.0,
        unit="degC",
    )

    assert constraint.operator == ConstraintOperator.GTE
    assert constraint.target == pytest.approx(5.0)


def test_pareto_strict_dominance():
    candidate_a = {
        "cost": 100.0,
        "junction_temperature": 70.0,
    }

    candidate_b = {
        "cost": 150.0,
        "junction_temperature": 75.0,
    }

    assert ParetoAnalyzer.dominates(
        candidate_a,
        candidate_b,
    )


def test_pareto_equal_vectors_not_dominant():
    candidate = {
        "cost": 100.0,
        "junction_temperature": 70.0,
    }

    assert not ParetoAnalyzer.dominates(
        candidate,
        candidate,
    )


def test_pareto_tradeoff_not_dominant():
    candidate_a = {
        "cost": 100.0,
        "junction_temperature": 75.0,
    }

    candidate_b = {
        "cost": 150.0,
        "junction_temperature": 65.0,
    }

    assert not ParetoAnalyzer.dominates(
        candidate_a,
        candidate_b,
    )

    assert not ParetoAnalyzer.dominates(
        candidate_b,
        candidate_a,
    )


def test_pareto_dominance_transitivity():
    candidate_a = {
        "cost": 100.0,
        "temperature": 65.0,
    }

    candidate_b = {
        "cost": 120.0,
        "temperature": 70.0,
    }

    candidate_c = {
        "cost": 150.0,
        "temperature": 80.0,
    }

    assert ParetoAnalyzer.dominates(
        candidate_a,
        candidate_b,
    )

    assert ParetoAnalyzer.dominates(
        candidate_b,
        candidate_c,
    )

    assert ParetoAnalyzer.dominates(
        candidate_a,
        candidate_c,
    )


def test_pareto_single_metric_dominance():
    candidate_a = {
        "cost": 100.0,
    }

    candidate_b = {
        "cost": 150.0,
    }

    assert ParetoAnalyzer.dominates(
        candidate_a,
        candidate_b,
    )


def test_weighted_score():
    result = RankingEngine.weighted_score(
        metrics={
            "thermal": 2.0,
            "cost": 4.0,
        },
        weights={
            "thermal": 0.25,
            "cost": 0.75,
        },
    )

    assert result == pytest.approx(3.5)


def test_weighted_score_with_normalised_weights():
    metrics = {
        "thermal": 0.8,
        "cost": 0.6,
        "robustness": 0.9,
    }

    weights = {
        "thermal": 0.4,
        "cost": 0.3,
        "robustness": 0.3,
    }

    result = RankingEngine.weighted_score(
        metrics,
        weights,
    )

    expected = (
        0.8 * 0.4
        + 0.6 * 0.3
        + 0.9 * 0.3
    )

    assert sum(weights.values()) == pytest.approx(1.0)
    assert result == pytest.approx(expected)


def test_zero_weights_yield_zero_score():
    result = RankingEngine.weighted_score(
        metrics={
            "thermal": 2.0,
            "cost": 4.0,
        },
        weights={
            "thermal": 0.0,
            "cost": 0.0,
        },
    )

    assert result == pytest.approx(0.0)


def test_weighted_score_is_deterministic():
    metrics = {
        "thermal": 0.75,
        "cost": 0.65,
    }

    weights = {
        "thermal": 0.6,
        "cost": 0.4,
    }

    first = RankingEngine.weighted_score(
        metrics,
        weights,
    )

    second = RankingEngine.weighted_score(
        metrics,
        weights,
    )

    assert first == pytest.approx(second)


def test_sensitivity_result_contract():
    result = SensitivityResult(
        parameter="flow_lpm",
        baseline_value=180.0,
        perturbed_value=162.0,
        response_difference_pct=3.5,
    )

    assert result.parameter == "flow_lpm"
    assert result.baseline_value == pytest.approx(180.0)
    assert result.perturbed_value == pytest.approx(162.0)

    assert result.response_difference_pct == pytest.approx(
        3.5
    )


def test_uncertainty_result_contract():
    result = UncertaintyResult(
        metric="junction_temperature_degc",
        mean=70.0,
        standard_deviation=2.0,
        p05=66.0,
        p50=70.0,
        p95=74.0,
    )

    assert result.metric == "junction_temperature_degc"
    assert result.mean == pytest.approx(70.0)
    assert result.standard_deviation == pytest.approx(2.0)


def test_uncertainty_percentile_order():
    result = UncertaintyResult(
        metric="thermal_margin_degc",
        mean=15.0,
        standard_deviation=3.0,
        p05=10.0,
        p50=15.0,
        p95=20.0,
    )

    assert result.p05 <= result.p50 <= result.p95
    assert result.standard_deviation >= 0.0