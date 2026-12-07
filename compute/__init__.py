"""
PhysOps Compute Package
=======================

Compute-cooling architecture assessments
supporting decision assurance and trade studies.

Author:
   Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from physops.compute.architecture import (
    ComputeArchitecture,
    ComputeArchitectureResult,
    ComputeArchitectureAssessment,
)

from physops.compute.die import (
    ComputeDie,
)

from physops.compute.tim import (
    ThermalInterfaceMaterial,
)

from physops.compute.coldplate import (
    ColdPlate,
)

from physops.compute.coolant import (
    Coolant,
)

__all__ = [
    "ComputeArchitecture",
    "ComputeArchitectureResult",
    "ComputeArchitectureAssessment",
    "ComputeDie",
    "ThermalInterfaceMaterial",
    "ColdPlate",
    "Coolant",
]