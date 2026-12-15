"""
PhysOps Shared Test Fixtures
============================

Provides deterministic, synthetic engineering fixtures
for automated testing across the PhysOps repository.

Scope
-----
- Battery architecture fixtures
- Compute cooling architecture fixtures
- Compute die definitions
- Thermal interface materials
- Cold-plate definitions
- Coolant properties
- Reproducible engineering test conditions

All engineering values are synthetic and intended
exclusively for software verification.

These fixtures do not represent validated commercial
battery systems, AI accelerators or cooling equipment.

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

from typing import Any

import pytest

from physops.battery import BatteryArchitecture

from physops.compute import (
    ColdPlate,
    ComputeArchitecture,
    ComputeDie,
    Coolant,
    ThermalInterfaceMaterial,
)


# ============================================================================
# BATTERY ARCHITECTURE FIXTURES
# ============================================================================


@pytest.fixture
def battery_architecture() -> BatteryArchitecture:
    """
    Representative synthetic battery cooling architecture.

    Provides a common architecture definition for:

    - Thermal assessment
    - Ageing assessment
    - Safety assessment
    - Cost assessment
    - Requirements compliance
    - Architecture trade studies
    """

    return BatteryArchitecture(
        architecture_id="BAT-TEST-001",
        title="Synthetic Liquid Cold Plate",
        cooling_strategy="Liquid",
        coolant_type="Water-Glycol",
        description=(
            "Synthetic battery cooling architecture "
            "used exclusively for PhysOps verification."
        ),
    )


@pytest.fixture
def battery_operating_conditions() -> dict[str, float]:
    """
    Representative nominal battery operating conditions.

    Values are synthetic and are not associated
    with any commercial battery programme.
    """

    return {
        "ambient_temperature_degc": 30.0,
        "heat_load_w": 3000.0,
        "heat_rejection_capability_w": 7500.0,
        "duty_factor": 0.8,
    }


@pytest.fixture
def battery_fault_conditions() -> dict[str, float]:
    """
    Representative degraded battery cooling condition.

    Cooling capability is reduced by 20 percent
    relative to the nominal reference condition.
    """

    nominal_capacity_w = 7500.0
    cooling_reduction_fraction = 0.20

    return {
        "ambient_temperature_degc": 30.0,
        "heat_load_w": 3000.0,
        "heat_rejection_capability_w": (
            nominal_capacity_w
            * (1.0 - cooling_reduction_fraction)
        ),
        "cooling_reduction_fraction": cooling_reduction_fraction,
    }


# ============================================================================
# COMPUTE COOLING FIXTURES
# ============================================================================


@pytest.fixture
def compute_architecture() -> ComputeArchitecture:
    """
    Representative synthetic direct-to-chip architecture.

    Used for architecture-level thermal, cost and
    decision-assurance tests.
    """

    return ComputeArchitecture(
        architecture_id="CMP-TEST-001",
        title="Synthetic Direct-to-Chip Cooling",
        cooling_strategy="Direct-to-Chip",
        coolant_name="Water-Glycol",
        description=(
            "Synthetic compute cooling architecture "
            "used exclusively for PhysOps verification."
        ),
    )


@pytest.fixture
def compute_die() -> ComputeDie:
    """
    Representative synthetic compute die.

    The 1200 W thermal load is an illustrative
    component-level value, not a supplier specification.
    """

    return ComputeDie(
        die_id="DIE-TEST-001",
        title="Synthetic AI Accelerator",
        area_mm2=800.0,
        power_w=1200.0,
        max_junction_temperature_degc=85.0,
    )


@pytest.fixture
def thermal_interface_material() -> ThermalInterfaceMaterial:
    """
    Representative synthetic thermal interface material.
    """

    return ThermalInterfaceMaterial(
        tim_id="TIM-TEST-001",
        title="Synthetic Thermal Interface Material",
        conductivity_w_per_mk=8.0,
        thickness_um=50.0,
        cost_gbp=5.0,
    )


@pytest.fixture
def coldplate() -> ColdPlate:
    """
    Representative synthetic liquid cold plate.

    Heat rejection, pressure drop, mass and cost
    are illustrative engineering assumptions.
    """

    return ColdPlate(
        coldplate_id="CP-TEST-001",
        title="Synthetic Liquid Cold Plate",
        heat_rejection_capability_w=3000.0,
        pressure_drop_kpa=30.0,
        mass_kg=7.0,
        cost_gbp=180.0,
    )


@pytest.fixture
def coolant() -> Coolant:
    """
    Representative synthetic water-glycol coolant.

    Thermophysical properties are fixed reference
    values for deterministic software tests.
    """

    return Coolant(
        coolant_id="CL-TEST-001",
        title="Synthetic Water-Glycol Coolant",
        density_kg_per_m3=1050.0,
        specific_heat_j_per_kgk=3800.0,
        conductivity_w_per_mk=0.55,
        cost_index=1.2,
    )


@pytest.fixture
def compute_components(
    compute_architecture: ComputeArchitecture,
    compute_die: ComputeDie,
    thermal_interface_material: ThermalInterfaceMaterial,
    coldplate: ColdPlate,
    coolant: Coolant,
) -> dict[str, Any]:
    """
    Assemble compute-cooling assessment inputs.

    Dictionary keys match the existing
    ThermalAssessment.evaluate() interface.
    """

    return {
        "architecture": compute_architecture,
        "die": compute_die,
        "tim": thermal_interface_material,
        "coldplate": coldplate,
        "coolant": coolant,
    }


@pytest.fixture
def compute_operating_conditions() -> dict[str, float]:
    """
    Representative compute-cooling operating conditions.

    Includes nominal and elevated inlet-temperature
    cases relevant to the PhysOps 120 kW rack study.
    """

    return {
        "ambient_temperature_degc": 30.0,
        "coolant_inlet_temperature_degc": 35.0,
        "elevated_inlet_temperature_degc": 45.0,
        "rack_it_load_kw": 120.0,
        "annual_energy_kwh": 12000.0,
    }


@pytest.fixture
def compute_fault_conditions() -> dict[str, float]:
    """
    Representative 20 percent coolant-flow reduction.

    The current compute thermal model does not accept
    flow rate directly. This fixture supports future
    fault-model integration and verification.
    """

    nominal_flow_lpm = 180.0
    flow_reduction_fraction = 0.20

    return {
        "nominal_flow_lpm": nominal_flow_lpm,
        "fault_flow_lpm": (
            nominal_flow_lpm
            * (1.0 - flow_reduction_fraction)
        ),
        "flow_reduction_fraction": flow_reduction_fraction,
    }


# ============================================================================
# REQUIREMENTS AND DECISION-ASSURANCE FIXTURES
# ============================================================================


@pytest.fixture
def engineering_limits() -> dict[str, float]:
    """
    Common synthetic engineering acceptance limits.

    These limits support test consistency and
    do not represent certified operating thresholds.
    """

    return {
        "battery_max_temperature_degc": 45.0,
        "battery_minimum_thermal_margin_degc": 5.0,
        "battery_maximum_ageing_index": 1.0,
        "compute_max_junction_temperature_degc": 85.0,
        "compute_minimum_thermal_margin_degc": 5.0,
    }


@pytest.fixture
def uncertainty_configuration() -> dict[str, float | int]:
    """
    Deterministic uncertainty-analysis configuration.

    Supports reproducible statistical reference tests.
    """

    return {
        "random_seed": 42,
        "monte_carlo_samples": 10000,
        "confidence_level": 0.95,
        "heat_load_variation_fraction": 0.10,
        "temperature_variation_degc": 5.0,
        "flow_reduction_fraction": 0.20,
    }
