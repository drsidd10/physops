"""
Compute Cooling Architecture Study
==================================

Reference PhysOps compute-cooling
trade-study workflow.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from physops.compute import (
    ColdPlate,
    ComputeArchitecture,
    ComputeDie,
    Coolant,
    ThermalInterfaceMaterial,
)

from physops.compute.cost import (
    CostAssessment,
)

from physops.compute.thermal import (
    ThermalAssessment,
)


def main() -> None:

    architecture = ComputeArchitecture(
        architecture_id="CMP-ARCH-001",
        title="Direct-To-Chip Cooling",
        cooling_strategy="Direct-To-Chip",
        coolant_name="Water-Glycol",
        description="Study architecture.",
    )

    die = ComputeDie(
        die_id="DIE-001",
        title="AI Accelerator",
        area_mm2=800.0,
        power_w=1200.0,
        max_junction_temperature_degc=85.0,
    )

    tim = ThermalInterfaceMaterial(
        tim_id="TIM-001",
        title="High Conductivity TIM",
        conductivity_w_per_mk=8.0,
        thickness_um=50.0,
        cost_gbp=5.0,
    )

    coldplate = ColdPlate(
        coldplate_id="CP-001",
        title="Performance Cold Plate",
        heat_rejection_capability_w=3000.0,
        pressure_drop_kpa=30.0,
        mass_kg=7.0,
        cost_gbp=180.0,
    )

    coolant = Coolant(
        coolant_id="CL-001",
        title="Water Glycol",
        density_kg_per_m3=1050.0,
        specific_heat_j_per_kgk=3800.0,
        conductivity_w_per_mk=0.55,
        cost_index=1.2,
    )

    thermal = ThermalAssessment()

    thermal_result = thermal.evaluate(
        architecture=architecture,
        die=die,
        tim=tim,
        coldplate=coldplate,
        coolant=coolant,
        ambient_temperature_degc=30.0,
    )

    cost = CostAssessment()

    cost_result = cost.evaluate(
        coldplate=coldplate,
        coolant=coolant,
        annual_energy_kwh=12000.0,
    )

    print(
        "\n=== Compute Cooling Study ==="
    )

    print(
        f"Junction Temperature: "
        f"{thermal_result.junction_temperature_degc:.2f} degC"
    )

    print(
        f"Thermal Margin: "
        f"{thermal_result.thermal_margin_degc:.2f} degC"
    )

    print(
        f"Capital Cost: "
        f"{cost_result.capital_cost_gbp:.2f} GBP"
    )

    print(
        f"Cost Compliant: "
        f"{cost_result.compliant}"
    )


if __name__ == "__main__":
    main()