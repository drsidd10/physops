"""
PhysOps Scenario Definitions
============================

Scenarios define the operating conditions
under which architectures are evaluated.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True, slots=True)
class Scenario:
    """
    Engineering evaluation scenario.
    """

    scenario_id: str

    title: str

    description: str

    operating_conditions: dict[str, Any]

    assumptions: dict[str, Any] = field(
        default_factory=dict
    )

    metadata: dict[str, Any] = field(
        default_factory=dict
    )


@dataclass(frozen=True, slots=True)
class ScenarioSet:
    """
    Collection of scenarios used for
    trade studies and architecture evaluation.
    """

    name: str

    scenarios: list[Scenario]

    @property
    def count(self) -> int:
        return len(self.scenarios)

    @property
    def scenario_ids(self) -> list[str]:

        return [
            scenario.scenario_id
            for scenario in self.scenarios
        ]