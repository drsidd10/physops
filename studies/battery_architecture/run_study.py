"""
Battery Architecture Demonstrator
=================================

Example battery architecture trade study.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from physops.battery import (
    AgeingAssessment,
    BatteryArchitecture,
    CostAssessment,
    SafetyAssessment,
    ThermalAssessment,
)


def main() -> None:

    architecture = BatteryArchitecture(
        architecture_id="BAT-ARCH-001",
        title="Air Cooling",
        cooling_strategy="Air",
        coolant_type="Air",
        description="Study architecture.",
    )

    thermal = ThermalAssessment()

    thermal_result = thermal.evaluate(
        architecture=architecture,
        ambient_temperature_degc=30.0,
        heat_load_w=3000.0,
        heat_rejection_capability_w=5000.0,
    )

    ageing = AgeingAssessment()

    ageing_result = ageing.evaluate(
        average_temperature_degc=
        thermal_result.peak_temperature_degc,
        duty_factor=0.7,
    )

    safety = SafetyAssessment()

    safety_result = safety.evaluate(
        thermal_margin_degc=
        thermal_result.thermal_margin_degc,
    )

    cost = CostAssessment()

    cost_result = cost.evaluate(
        component_cost_gbp=25.0,
        mass_kg=4.0,
        auxiliary_power_w=100.0,
    )

    print(
        "\n=== Battery Architecture Study ==="
    )

    print(
        f"Peak Temperature: "
        f"{thermal_result.peak_temperature_degc:.2f} degC"
    )

    print(
        f"Ageing Index: "
        f"{ageing_result.ageing_index:.2f}"
    )

    print(
        f"Safety Compliant: "
        f"{safety_result.compliant}"
    )

    print(
        f"Cost (GBP): "
        f"{cost_result.cooling_cost_gbp:.2f}"
    )


if __name__ == "__main__":
    main()
