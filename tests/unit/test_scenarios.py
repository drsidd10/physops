"""
PhysOps Scenarios Unit Tests
============================

Verifies engineering scenario definitions, operating
conditions, fault classifications and scenario collections.

Scope
-----
- Scenario definitions
- Scenario metadata
- Scenario collections
- Battery operating conditions
- Compute operating conditions
- Fault-case definitions
- Fault severity classifications
- Data integrity and immutability

These tests verify scenario data contracts and
software behaviour. They do not establish physical
validity or operational safety compliance.

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from physops.scenarios import (
    Scenario,
    ScenarioSet,
    OperatingCondition,
    BatteryOperatingCondition,
    ComputeOperatingCondition,
    FaultCase,
    FaultSeverity,
    BatteryFaultCase,
    ComputeFaultCase,
)


@pytest.fixture
def nominal_scenario():
    return Scenario(
        scenario_id="SCN-001",
        title="Nominal Operation",
        description="Synthetic nominal operating condition.",
        operating_conditions={
            "ambient_temperature_degc": 30.0,
            "heat_load_w": 3000.0,
        },
        assumptions={
            "steady_state": True,
        },
        metadata={
            "source": "synthetic",
        },
    )


def test_scenario_contract(nominal_scenario):
    assert nominal_scenario.scenario_id == "SCN-001"
    assert nominal_scenario.title == "Nominal Operation"

    assert (
        nominal_scenario.operating_conditions[
            "ambient_temperature_degc"
        ]
        == pytest.approx(30.0)
    )

    assert nominal_scenario.assumptions["steady_state"] is True
    assert nominal_scenario.metadata["source"] == "synthetic"


def test_scenario_default_dictionaries_are_independent():
    first = Scenario(
        scenario_id="SCN-001",
        title="First Scenario",
        description="Synthetic test.",
        operating_conditions={"heat_load_w": 3000.0},
    )

    second = Scenario(
        scenario_id="SCN-002",
        title="Second Scenario",
        description="Synthetic test.",
        operating_conditions={"heat_load_w": 5000.0},
    )

    first.assumptions["source"] = "test"

    assert "source" not in second.assumptions


def test_scenario_set_contract(nominal_scenario):
    elevated = Scenario(
        scenario_id="SCN-002",
        title="Elevated Load",
        description="Synthetic high-load condition.",
        operating_conditions={
            "ambient_temperature_degc": 40.0,
            "heat_load_w": 6000.0,
        },
    )

    scenario_set = ScenarioSet(
        name="Battery Thermal Scenarios",
        scenarios=[nominal_scenario, elevated],
    )

    assert scenario_set.count == 2

    assert scenario_set.scenario_ids == [
        "SCN-001",
        "SCN-002",
    ]


def test_empty_scenario_set():
    scenario_set = ScenarioSet(
        name="Empty Scenario Set",
        scenarios=[],
    )

    assert scenario_set.count == 0
    assert scenario_set.scenario_ids == []


def test_scenario_immutability(nominal_scenario):
    with pytest.raises(FrozenInstanceError):
        nominal_scenario.title = "Modified Scenario"


def test_generic_operating_condition():
    condition = OperatingCondition(
        ambient_temperature_degc=35.0,
        duration_s=600.0,
        heat_load_w=120000.0,
    )

    assert condition.ambient_temperature_degc == pytest.approx(
        35.0
    )

    assert condition.duration_s == pytest.approx(600.0)
    assert condition.heat_load_w == pytest.approx(120000.0)


def test_battery_operating_condition():
    condition = BatteryOperatingCondition(
        ambient_temperature_degc=35.0,
        discharge_power_kw=80.0,
        charge_power_kw=0.0,
        state_of_charge_pct=60.0,
        duration_s=1800.0,
    )

    assert condition.discharge_power_kw == pytest.approx(80.0)
    assert condition.charge_power_kw == pytest.approx(0.0)
    assert condition.state_of_charge_pct == pytest.approx(60.0)
    assert condition.duration_s == pytest.approx(1800.0)


def test_compute_operating_condition():
    condition = ComputeOperatingCondition(
        ambient_temperature_degc=30.0,
        chip_power_w=1200.0,
        coolant_inlet_temperature_degc=45.0,
        flow_rate_lpm=180.0,
        duration_s=600.0,
    )

    assert condition.chip_power_w == pytest.approx(1200.0)

    assert (
        condition.coolant_inlet_temperature_degc
        == pytest.approx(45.0)
    )

    assert condition.flow_rate_lpm == pytest.approx(180.0)


@pytest.mark.parametrize(
    "severity",
    [
        FaultSeverity.LOW,
        FaultSeverity.MEDIUM,
        FaultSeverity.HIGH,
        FaultSeverity.CRITICAL,
    ],
)
def test_fault_severity_contract(severity):
    fault = FaultCase(
        fault_id="FLT-001",
        title="Cooling Fault",
        description="Synthetic cooling-system fault.",
        severity=severity,
        expected_behaviour="Operating limits shall be assessed.",
    )

    assert fault.severity == severity
    assert fault.fault_id == "FLT-001"


def test_battery_fault_case():
    fault = BatteryFaultCase(
        fault_id="FLT-BAT-001",
        title="Battery Cooling Failure",
        description="Complete loss of active cooling.",
        severity=FaultSeverity.CRITICAL,
        expected_behaviour="Thermal limits shall be assessed.",
    )

    assert isinstance(fault, FaultCase)
    assert fault.severity == FaultSeverity.CRITICAL


def test_compute_fault_case():
    fault = ComputeFaultCase(
        fault_id="FLT-CMP-001",
        title="Coolant Flow Imbalance",
        description="20 percent reduction in coolant flow.",
        severity=FaultSeverity.HIGH,
        expected_behaviour="Junction-temperature margin shall be assessed.",
    )

    assert isinstance(fault, FaultCase)
    assert fault.severity == FaultSeverity.HIGH


def test_fault_severity_values():
    expected = {
        "Low",
        "Medium",
        "High",
        "Critical",
    }

    actual = {
        severity.value
        for severity in FaultSeverity
    }

    assert actual == expected