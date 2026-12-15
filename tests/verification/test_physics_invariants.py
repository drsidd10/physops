"""
PhysOps Physics Verification Tests
==================================

Verifies expected physical behaviour and numerical
consistency of reduced-order battery and compute models.

These tests provide implementation-level verification.
They do not constitute experimental validation.

Scope
-----
- Thermal monotonicity
- Energy-load response
- Thermal margin consistency
- Input validation
- Numerical stability
- Architecture-independent physical invariants

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

import math

import pytest

from physops.battery import (
    BatteryArchitecture,
    ThermalAssessment as BatteryThermalAssessment,
)

from physops.compute import (
    ColdPlate,
    ComputeArchitecture,
    ComputeDie,
    Coolant,
    ThermalInterfaceMaterial,
)

from physops.compute.thermal import (
    ThermalAssessment as ComputeThermalAssessment,
)


@pytest.fixture
def battery_architecture() -> BatteryArchitecture:
    """Synthetic battery cooling architecture."""

    return BatteryArchitecture(
        architecture_id="BAT-VER-001",
        title="Liquid Cooling",
        cooling_strategy="Liquid",
        coolant_type="Water-Glycol",
        description="Physics verification architecture.",
    )


@pytest.fixture
def compute_components() -> dict:
    """Controlled compute cooling components."""

    return {
        "architecture": ComputeArchitecture(
            architecture_id="CMP-VER-001",
            title="Direct-to-Chip",
            cooling_strategy="Direct-to-Chip",
            coolant_name="Water-Glycol",
            description="Physics verification architecture.",
        ),
        "die": ComputeDie(
            die_id="DIE-VER-001",
            title="AI Accelerator",
            area_mm2=800.0,
            power_w=1200.0,
            max_junction_temperature_degc=85.0,
        ),
        "tim": ThermalInterfaceMaterial(
            tim_id="TIM-VER-001",
            title="Thermal Interface",
            conductivity_w_per_mk=8.0,
            thickness_um=50.0,
            cost_gbp=5.0,
        ),
        "coldplate": ColdPlate(
            coldplate_id="CP-VER-001",
            title="Liquid Cold Plate",
            heat_rejection_capability_w=3000.0,
            pressure_drop_kpa=30.0,
            mass_kg=7.0,
            cost_gbp=180.0,
        ),
        "coolant": Coolant(
            coolant_id="CL-VER-001",
            title="Water-Glycol",
            density_kg_per_m3=1050.0,
            specific_heat_j_per_kgk=3800.0,
            conductivity_w_per_mk=0.55,
            cost_index=1.2,
        ),
    }


@pytest.mark.parametrize(
    "ambient_temperature_degc",
    [20.0, 25.0, 30.0, 35.0, 40.0, 45.0],
)
def test_battery_temperature_increases_with_ambient(
    battery_architecture: BatteryArchitecture,
    ambient_temperature_degc: float,
) -> None:
    """Increasing ambient temperature must increase predicted temperature."""

    model = BatteryThermalAssessment()

    baseline = model.evaluate(
        battery_architecture,
        ambient_temperature_degc,
        3000.0,
        7500.0,
    )

    elevated = model.evaluate(
        battery_architecture,
        ambient_temperature_degc + 1.0,
        3000.0,
        7500.0,
    )

    assert elevated.peak_temperature_degc > baseline.peak_temperature_degc


@pytest.mark.parametrize(
    "heat_load_w",
    [1000.0, 2000.0, 3000.0, 5000.0, 7000.0],
)
def test_battery_temperature_increases_with_heat_load(
    battery_architecture: BatteryArchitecture,
    heat_load_w: float,
) -> None:
    """Increasing thermal load must increase predicted temperature."""

    model = BatteryThermalAssessment()

    baseline = model.evaluate(
        battery_architecture,
        30.0,
        heat_load_w,
        7500.0,
    )

    elevated = model.evaluate(
        battery_architecture,
        30.0,
        heat_load_w + 500.0,
        7500.0,
    )

    assert elevated.peak_temperature_degc > baseline.peak_temperature_degc


def test_battery_improved_cooling_reduces_temperature(
    battery_architecture: BatteryArchitecture,
) -> None:
    """Greater heat rejection capability should reduce predicted temperature."""

    model = BatteryThermalAssessment()

    low_capacity = model.evaluate(
        battery_architecture,
        30.0,
        5000.0,
        5000.0,
    )

    high_capacity = model.evaluate(
        battery_architecture,
        30.0,
        5000.0,
        10000.0,
    )

    assert (
        high_capacity.peak_temperature_degc
        < low_capacity.peak_temperature_degc
    )


def test_battery_thermal_margin_identity(
    battery_architecture: BatteryArchitecture,
) -> None:
    """Thermal margin must equal the limit minus predicted temperature."""

    result = BatteryThermalAssessment().evaluate(
        battery_architecture,
        35.0,
        5000.0,
        7500.0,
    )

    expected_margin = 45.0 - result.peak_temperature_degc

    assert result.thermal_margin_degc == pytest.approx(
        expected_margin,
        abs=0.02,
    )


def test_battery_results_are_finite(
    battery_architecture: BatteryArchitecture,
) -> None:
    """Valid inputs must produce finite numerical results."""

    result = BatteryThermalAssessment().evaluate(
        battery_architecture,
        30.0,
        3000.0,
        7500.0,
    )

    values = (
        result.peak_temperature_degc,
        result.temperature_spread_degc,
        result.thermal_margin_degc,
    )

    assert all(math.isfinite(value) for value in values)


@pytest.mark.parametrize(
    "ambient_temperature_degc",
    [20.0, 25.0, 30.0, 35.0, 40.0],
)
def test_compute_junction_temperature_increases_with_ambient(
    compute_components: dict,
    ambient_temperature_degc: float,
) -> None:
    """Higher ambient temperature must increase junction temperature."""

    model = ComputeThermalAssessment()

    baseline = model.evaluate(
        **compute_components,
        ambient_temperature_degc=ambient_temperature_degc,
    )

    elevated = model.evaluate(
        **compute_components,
        ambient_temperature_degc=ambient_temperature_degc + 5.0,
    )

    assert (
        elevated.junction_temperature_degc
        > baseline.junction_temperature_degc
    )


def test_compute_thermal_margin_identity(
    compute_components: dict,
) -> None:
    """Junction margin must equal device limit minus predicted temperature."""

    result = ComputeThermalAssessment().evaluate(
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


def test_compute_results_are_finite(
    compute_components: dict,
) -> None:
    """Valid compute inputs must produce finite numerical results."""

    result = ComputeThermalAssessment().evaluate(
        **compute_components,
        ambient_temperature_degc=30.0,
    )

    values = (
        result.junction_temperature_degc,
        result.thermal_resistance_kw,
        result.thermal_margin_degc,
    )

    assert all(math.isfinite(value) for value in values)


def test_compute_thermal_resistance_positive(
    compute_components: dict,
) -> None:
    """Effective thermal resistance must remain positive."""

    result = ComputeThermalAssessment().evaluate(
        **compute_components,
        ambient_temperature_degc=30.0,
    )

    assert result.thermal_resistance_kw > 0.0


def test_compute_invalid_ambient_rejected(
    compute_components: dict,
) -> None:
    """Temperatures outside the supported model range must be rejected."""

    model = ComputeThermalAssessment()

    with pytest.raises(ValueError):
        model.evaluate(
            **compute_components,
            ambient_temperature_degc=-100.0,
        )

    with pytest.raises(ValueError):
        model.evaluate(
            **compute_components,
            ambient_temperature_degc=100.0,
        )