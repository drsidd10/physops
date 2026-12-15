"""
PhysOps Compute Cooling Unit Tests
==================================

Verifies compute-cooling component definitions,
thermal assessments, numerical consistency,
cost evaluation and input validation.

Scope
-----
- Compute die
- Thermal interface materials
- Cold-plate definitions
- Coolant properties
- Junction temperature assessment
- Thermal resistance
- Operating margin
- Cost compliance
- Invalid-input handling

These tests verify software behaviour and selected
engineering invariants, not experimental model validity.

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

import math

import pytest

from physops.compute import (
    ComputeArchitecture,
    ComputeDie,
    ThermalInterfaceMaterial,
    ColdPlate,
    Coolant,
)

from physops.compute.thermal import ThermalAssessment
from physops.compute.cost import CostAssessment


@pytest.fixture
def compute_components():
    return {
        "architecture": ComputeArchitecture(
            architecture_id="CMP-TEST-001",
            title="Direct-to-Chip",
            cooling_strategy="Direct-to-Chip",
            coolant_name="Water-Glycol",
            description="Synthetic compute architecture.",
        ),
        "die": ComputeDie(
            die_id="DIE-001",
            title="AI Accelerator",
            area_mm2=800.0,
            power_w=1200.0,
            max_junction_temperature_degc=85.0,
        ),
        "tim": ThermalInterfaceMaterial(
            tim_id="TIM-001",
            title="Thermal Interface",
            conductivity_w_per_mk=8.0,
            thickness_um=50.0,
            cost_gbp=5.0,
        ),
        "coldplate": ColdPlate(
            coldplate_id="CP-001",
            title="Liquid Cold Plate",
            heat_rejection_capability_w=3000.0,
            pressure_drop_kpa=30.0,
            mass_kg=7.0,
            cost_gbp=180.0,
        ),
        "coolant": Coolant(
            coolant_id="CL-001",
            title="Water-Glycol",
            density_kg_per_m3=1050.0,
            specific_heat_j_per_kgk=3800.0,
            conductivity_w_per_mk=0.55,
            cost_index=1.2,
        ),
    }


def test_compute_architecture_contract(compute_components):
    architecture = compute_components["architecture"]

    assert architecture.architecture_id == "CMP-TEST-001"
    assert architecture.cooling_strategy == "Direct-to-Chip"


@pytest.mark.parametrize(
    "ambient",
    [20.0, 30.0, 40.0],
)
def test_junction_temperature_increases_with_ambient(
    compute_components,
    ambient,
):
    model = ThermalAssessment()

    baseline = model.evaluate(
        **compute_components,
        ambient_temperature_degc=ambient,
    )

    elevated = model.evaluate(
        **compute_components,
        ambient_temperature_degc=ambient + 5.0,
    )

    assert (
        elevated.junction_temperature_degc
        > baseline.junction_temperature_degc
    )


def test_thermal_margin_consistency(compute_components):
    result = ThermalAssessment().evaluate(
        **compute_components,
        ambient_temperature_degc=30.0,
    )

    expected_margin = (
        compute_components["die"].max_junction_temperature_degc
        - result.junction_temperature_degc
    )

    assert result.thermal_margin_degc == pytest.approx(
        expected_margin,
        abs=0.02,
    )

    assert result.compliant == (
        result.thermal_margin_degc >= 0.0
    )


def test_thermal_results_are_finite(compute_components):
    result = ThermalAssessment().evaluate(
        **compute_components,
        ambient_temperature_degc=30.0,
    )

    assert math.isfinite(result.junction_temperature_degc)
    assert math.isfinite(result.thermal_resistance_kw)
    assert math.isfinite(result.thermal_margin_degc)

    assert result.thermal_resistance_kw > 0.0


@pytest.mark.parametrize(
    "ambient",
    [-61.0, 86.0],
)
def test_invalid_ambient_temperature(
    compute_components,
    ambient,
):
    with pytest.raises(ValueError):
        ThermalAssessment().evaluate(
            **compute_components,
            ambient_temperature_degc=ambient,
        )


def test_die_power_density():
    die = ComputeDie(
        "DIE-001",
        "Synthetic Accelerator",
        800.0,
        1200.0,
        85.0,
    )

    assert die.power_density_w_per_mm2 == pytest.approx(
        1.5
    )


@pytest.mark.parametrize(
    "area,power",
    [
        (0.0, 100.0),
        (-1.0, 100.0),
        (800.0, 0.0),
    ],
)
def test_invalid_die_inputs(area, power):
    with pytest.raises(ValueError):
        ComputeDie(
            "DIE-001",
            "Synthetic",
            area,
            power,
            85.0,
        )


def test_tim_thermal_resistance_index():
    low_conductivity = ThermalInterfaceMaterial(
        "TIM-001",
        "Synthetic",
        4.0,
        50.0,
        5.0,
    )

    high_conductivity = ThermalInterfaceMaterial(
        "TIM-002",
        "Synthetic",
        8.0,
        50.0,
        5.0,
    )

    assert (
        high_conductivity.thermal_resistance_index
        < low_conductivity.thermal_resistance_index
    )


@pytest.mark.parametrize(
    "conductivity,thickness",
    [
        (0.0, 50.0),
        (-1.0, 50.0),
        (8.0, 0.0),
    ],
)
def test_invalid_tim_inputs(conductivity, thickness):
    with pytest.raises(ValueError):
        ThermalInterfaceMaterial(
            "TIM-001",
            "Synthetic",
            conductivity,
            thickness,
            5.0,
        )


@pytest.mark.parametrize(
    "capacity,pressure,mass",
    [
        (0.0, 30.0, 7.0),
        (3000.0, -1.0, 7.0),
        (3000.0, 30.0, -1.0),
    ],
)
def test_invalid_coldplate_inputs(
    capacity,
    pressure,
    mass,
):
    with pytest.raises(ValueError):
        ColdPlate(
            "CP-001",
            "Synthetic",
            capacity,
            pressure,
            mass,
            180.0,
        )


@pytest.mark.parametrize(
    "density,specific_heat,conductivity",
    [
        (0.0, 3800.0, 0.55),
        (1050.0, 0.0, 0.55),
        (1050.0, 3800.0, 0.0),
    ],
)
def test_invalid_coolant_inputs(
    density,
    specific_heat,
    conductivity,
):
    with pytest.raises(ValueError):
        Coolant(
            "CL-001",
            "Synthetic",
            density,
            specific_heat,
            conductivity,
            1.2,
        )


def test_compute_cost_assessment(compute_components):
    result = CostAssessment().evaluate(
        compute_components["coldplate"],
        compute_components["coolant"],
        annual_energy_kwh=12000.0,
    )

    assert result.capital_cost_gbp == pytest.approx(216.0)
    assert result.cooling_mass_kg == pytest.approx(7.0)
    assert result.operating_cost_index == pytest.approx(12.0)

    assert result.compliant is True


def test_compute_cost_compliance_threshold(
    compute_components,
):
    model = CostAssessment()

    compliant = model.evaluate(
        compute_components["coldplate"],
        compute_components["coolant"],
        12000.0,
    )

    expensive_plate = ColdPlate(
        "CP-002",
        "High-Cost Cold Plate",
        3000.0,
        30.0,
        7.0,
        300.0,
    )

    non_compliant = model.evaluate(
        expensive_plate,
        compute_components["coolant"],
        12000.0,
    )

    assert compliant.compliant is True
    assert non_compliant.compliant is False


@pytest.mark.parametrize(
    "annual_energy",
    [-1.0, -100.0],
)
def test_invalid_annual_energy(
    compute_components,
    annual_energy,
):
    with pytest.raises(ValueError):
        CostAssessment().evaluate(
            compute_components["coldplate"],
            compute_components["coolant"],
            annual_energy,
        )