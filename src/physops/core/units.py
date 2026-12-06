"""
PhysOps Engineering Units
=========================

Canonical engineering units used throughout
requirements, verification, uncertainty and
trade-study workflows.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Unit:
    """
    Engineering unit definition.
    """

    symbol: str

    description: str


TEMPERATURE_C = Unit(
    symbol="degC",
    description="Degrees Celsius",
)

TEMPERATURE_K = Unit(
    symbol="K",
    description="Kelvin",
)

POWER_W = Unit(
    symbol="W",
    description="Watts",
)

ENERGY_KWH = Unit(
    symbol="kWh",
    description="Kilowatt hours",
)

TIME_S = Unit(
    symbol="s",
    description="Seconds",
)

MASS_KG = Unit(
    symbol="kg",
    description="Kilograms",
)

PRESSURE_KPA = Unit(
    symbol="kPa",
    description="Kilopascals",
)

THERMAL_RESISTANCE = Unit(
    symbol="K/W",
    description="Thermal resistance",
)

FLOW_RATE_LPM = Unit(
    symbol="LPM",
    description="Litres per minute",
)

COST_GBP = Unit(
    symbol="GBP",
    description="British Pounds",
)

DIMENSIONLESS = Unit(
    symbol="-",
    description="Dimensionless quantity",
)