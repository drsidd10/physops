"""
PhysOps Battery Unit Tests
==========================

Verifies battery thermal, ageing, safety and cost
assessments, including input validation, numerical
consistency and architecture-level compliance.

Scope
-----
- Battery architecture definitions
- Thermal assessment
- Thermal operating margins
- Ageing indicators
- Safety compliance
- Cost assessment
- Invalid-input handling
- Architecture compliance aggregation

These tests verify software behaviour and selected
engineering invariants, not experimental model validity.

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

import math

import pytest

from physops.battery import (
    BatteryArchitecture,
    BatteryArchitectureAssessment,
    ThermalAssessment,
    AgeingAssessment,
    SafetyAssessment,
    CostAssessment,
)


@pytest.fixture
def battery_architecture():
    return BatteryArchitecture(
        architecture_id="BAT-TEST-001",
        title="Liquid Cold Plate",
        cooling_strategy="Liquid",
        coolant_type="Water-Glycol",
        description="Synthetic battery test architecture.",
    )


def test_battery_architecture_contract(battery_architecture):
    assert battery_architecture.architecture_id == "BAT-TEST-001"
    assert battery_architecture.cooling_strategy == "Liquid"


@pytest.mark.parametrize(
    "ambient",
    [20.0, 30.0, 40.0],
)
def test_temperature_increases_with_ambient(
    battery_architecture,
    ambient,
):
    model = ThermalAssessment()

    baseline = model.evaluate(
        battery_architecture,
        ambient,
        3000.0,
        7500.0,
    )

    elevated = model.evaluate(
        battery_architecture,
        ambient + 5.0,
        3000.0,
        7500.0,
    )

    assert (
        elevated.peak_temperature_degc
        > baseline.peak_temperature_degc
    )


@pytest.mark.parametrize(
    "heat_load",
    [1000.0, 3000.0, 5000.0],
)
def test_temperature_increases_with_heat_load(
    battery_architecture,
    heat_load,
):
    model = ThermalAssessment()

    baseline = model.evaluate(
        battery_architecture,
        30.0,
        heat_load,
        7500.0,
    )

    elevated = model.evaluate(
        battery_architecture,
        30.0,
        heat_load + 1000.0,
        7500.0,
    )

    assert (
        elevated.peak_temperature_degc
        > baseline.peak_temperature_degc
    )


def test_improved_cooling_reduces_temperature(
    battery_architecture,
):
    model = ThermalAssessment()

    baseline = model.evaluate(
        battery_architecture,
        30.0,
        5000.0,
        5000.0,
    )

    improved = model.evaluate(
        battery_architecture,
        30.0,
        5000.0,
        10000.0,
    )

    assert (
        improved.peak_temperature_degc
        < baseline.peak_temperature_degc
    )


def test_thermal_margin_and_compliance(battery_architecture):
    result = ThermalAssessment().evaluate(
        battery_architecture,
        30.0,
        3000.0,
        7500.0,
    )

    assert result.thermal_margin_degc == pytest.approx(
        45.0 - result.peak_temperature_degc,
        abs=0.02,
    )

    assert result.compliant == (
        result.thermal_margin_degc >= 0.0
    )

    assert math.isfinite(result.peak_temperature_degc)
    assert math.isfinite(result.thermal_margin_degc)
    assert result.temperature_spread_degc >= 0.0


@pytest.mark.parametrize(
    "ambient,load,capacity",
    [
        (30.0, 0.0, 7500.0),
        (30.0, -100.0, 7500.0),
        (30.0, 3000.0, 0.0),
        (30.0, 3000.0, -100.0),
        (-61.0, 3000.0, 7500.0),
    ],
)
def test_invalid_thermal_inputs(
    battery_architecture,
    ambient,
    load,
    capacity,
):
    with pytest.raises(ValueError):
        ThermalAssessment().evaluate(
            battery_architecture,
            ambient,
            load,
            capacity,
        )


def test_ageing_increases_with_temperature():
    model = AgeingAssessment()

    baseline = model.evaluate(25.0, 0.8)
    elevated = model.evaluate(40.0, 0.8)

    assert elevated.ageing_index > baseline.ageing_index


def test_ageing_increases_with_duty_factor():
    model = AgeingAssessment()

    baseline = model.evaluate(30.0, 0.5)
    elevated = model.evaluate(30.0, 0.9)

    assert elevated.ageing_index > baseline.ageing_index


def test_ageing_compliance():
    model = AgeingAssessment()

    compliant = model.evaluate(25.0, 0.8)
    non_compliant = model.evaluate(40.0, 1.0)

    assert compliant.compliant is True
    assert non_compliant.compliant is False


@pytest.mark.parametrize(
    "temperature,duty",
    [
        (-61.0, 0.5),
        (121.0, 0.5),
        (25.0, -0.1),
    ],
)
def test_invalid_ageing_inputs(temperature, duty):
    with pytest.raises(ValueError):
        AgeingAssessment().evaluate(temperature, duty)


@pytest.mark.parametrize(
    "margin,expected",
    [
        (4.99, False),
        (5.0, True),
        (10.0, True),
    ],
)
def test_safety_margin_compliance(margin, expected):
    result = SafetyAssessment().evaluate(margin)

    assert result.compliant is expected


@pytest.mark.parametrize(
    "margin",
    [-101.0, 201.0],
)
def test_invalid_safety_margin(margin):
    with pytest.raises(ValueError):
        SafetyAssessment().evaluate(margin)


def test_cost_assessment():
    result = CostAssessment().evaluate(
        component_cost_gbp=80.0,
        mass_kg=9.0,
        auxiliary_power_w=350.0,
    )

    assert result.cooling_cost_gbp == pytest.approx(80.0)
    assert result.cooling_mass_kg == pytest.approx(9.0)
    assert result.operating_cost_index == pytest.approx(3.5)
    assert result.compliant is True


def test_cost_compliance_threshold():
    model = CostAssessment()

    assert model.evaluate(100.0, 9.0, 350.0).compliant
    assert not model.evaluate(150.0, 9.0, 350.0).compliant


@pytest.mark.parametrize(
    "cost,mass,power",
    [
        (-1.0, 9.0, 350.0),
        (80.0, -1.0, 350.0),
        (80.0, 9.0, -1.0),
    ],
)
def test_invalid_cost_inputs(cost, mass, power):
    with pytest.raises(ValueError):
        CostAssessment().evaluate(cost, mass, power)


@pytest.mark.parametrize(
    "thermal,safety,ageing,expected",
    [
        (True, True, True, True),
        (False, True, True, False),
        (True, False, True, False),
        (True, True, False, False),
    ],
)
def test_architecture_compliance(
    thermal,
    safety,
    ageing,
    expected,
):
    result = (
        BatteryArchitectureAssessment
        .determine_overall_compliance(
            thermal,
            safety,
            ageing,
        )
    )

    assert result is expected