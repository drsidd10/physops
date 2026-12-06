"""
PhysOps Operating Conditions
============================

Canonical operating-condition definitions.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class OperatingCondition:
    """
    Generic operating condition.
    """

    ambient_temperature_degc: float

    duration_s: float

    heat_load_w: float


@dataclass(frozen=True, slots=True)
class BatteryOperatingCondition:
    """
    Battery-system operating condition.
    """

    ambient_temperature_degc: float

    discharge_power_kw: float

    charge_power_kw: float

    state_of_charge_pct: float

    duration_s: float


@dataclass(frozen=True, slots=True)
class ComputeOperatingCondition:
    """
    Compute-cooling operating condition.
    """

    ambient_temperature_degc: float

    chip_power_w: float

    coolant_inlet_temperature_degc: float

    flow_rate_lpm: float

    duration_s: float