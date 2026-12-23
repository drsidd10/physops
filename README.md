# PhysOps

### Engineering Decision Assurance for Physical Systems

**Physics-Based Modelling | Require**nts Traceability | Verification Evidence | Uncertainty Analysis | Architecture Trade Studies**

PhysOps is an open-source Python engineering project connecting physical-system models, engineering requirements, verification evidence and uncertainty analysis to support **transparent, reproducible and defensible engineering decisions**.

The project demonstrates a common decision-assurance methodology across two engineering domains:

- **Battery Systems:** Thermal-management architecture selection, ageing exposure, cooling-fault assessment and cost–performance trade-offs.
- **AI-Compute Cooling:** Architecture assessment for a synthetic 120 kW AI rack, including elevated inlet temperatures, coolant-flow imbalance, uncertainty and multi-objective decisions.

> **Project Status:** Public engineering demonstrator. Software verification demonstrated; experimental physical-model validation outstanding.

---

## Table of Contents

1. [Overview](#overview)
2. [Engineering Decision-Assurance Workflow](#engineering-decision-assurance-workflow)
3. [Core Capabilities](#core-capabilities)
4. [Repository Structure](#repository-structure)
5. [Battery Architecture Study](#battery-architecture-study)
6. [AI-Compute Cooling Study](#ai-compute-cooling-study)
7. [Uncertainty and Sensitivity](#uncertainty-and-sensitivity)
8. [Software Verification](#software-verification)
9. [Installation and Reproduction](#installation-and-reproduction)
10. [Documentation](#documentation)
11. [Limitations](#limitations)
12. [Licence, Citation and Author](#licence-citation-and-author)

---

## Overview

Engineering architecture selection requires balancing performance, safety-informed constraints, cost, energy consumption and uncertainty.

PhysOps connects six elements:

**Requirements → Physics → Verification → Uncertainty → Trade-Offs → Engineering Decision**

The objective is not simply to produce simulation results, but to explain **why an engineering architecture is preferred and what evidence supports that decision**.

---

## Engineering Decision-Assurance Workflow

<img width="1344" height="756" alt="physops_decision_assurance" src="https://github.com/user-attachments/assets/24ea35fd-b9ff-418f-a597-1e527cc7189a" />

*Figure 1. PhysOps engineering decision-assurance workflow.*

The methodology links:

1. Engineering requirements and operating scenarios.
2. Physics-based assessment of competing architectures.
3. Numerical verification and compliance evidence.
4. Uncertainty and sensitivity analysis.
5. Multi-objective architecture trade-offs.
6. Traceable engineering recommendations.

---

## Core Capabilities

| Capability | Description |
|---|---|
| Physics-Based Modelling | Reduced-order battery and compute thermal models |
| Requirements Engineering | Constraints, compliance evaluation and operating margins |
| Verification | Automated tests and numerical consistency checks |
| Traceability | Requirements, calculated outputs and decision evidence |
| Uncertainty | Monte Carlo analysis and statistical assessment |
| Sensitivity | Identification of influential engineering parameters |
| Multi-Objective Decisions | Pareto screening and architecture ranking |
| Engineering Governance | Decision records, risk management and technical debt |

---

## Repository Structure

```text
physops/
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── assets/
│   ├── architecture/
│   ├── battery/
│   ├── compute/
│   ├── uncertainty/
│   └── verification/
│
├── docs/
│   ├── PRODUCT_VISION.md
│   ├── OBJECTIVES.md
│   ├── REQUIREMENTS.md
│   ├── SYSTEM_ARCHITECTURE.md
│   ├── RISK_REGISTER.md
│   ├── ROADMAP.md
│   ├── TECHNICAL_DEBT.md
│   └── adr/
│       ├── ADR-001-domain-neutral-architecture.md
│       ├── ADR-002-battery-and-compute-case-studies.md
│       ├── ADR-003-reduced-order-models.md
│       ├── ADR-004-public-data-only.md
│       └── ADR-005-traceability-first-design.md
│
├── notebooks/
│   ├── 01_battery_trade_study.ipynb
│   ├── 02_compute_cooling_trade_study.ipynb
│   └── 03_uncertainty_and_sensitivity.ipynb
│
├── reports/
│   ├── battery/
│   │   └── BATTERY_DECISION_REPORT.md
│   └── compute/
│       └── COMPUTE_DECISION_REPORT.md
│
├── src/
│   └── physops/
│
├── studies/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── verification/
│   ├── acceptance/
│   ├── conftest.py
│   └── README.md
│
├── .gitignore
├── CHANGELOG.md
├── CITATION.cff
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── pyproject.toml
```

### Directory Responsibilities

| Directory | Purpose |
|---|---|
| `src/physops/` | Reusable Python engineering components |
| `studies/` | Domain-specific study configurations |
| `notebooks/` | Executable engineering demonstrations |
| `tests/` | Automated software verification |
| `reports/` | Engineering analysis and decision reports |
| `docs/` | Architecture, requirements, governance and roadmap |
| `assets/` | Engineering figures and verification evidence |
| `.github/workflows/` | Automated repository testing |

---

## Battery Architecture Study

**Notebook:** [01_battery_trade_study.ipynb](https://github.com/drsidd10/physops/blob/main/notebooks/01_battery_trade_study.ipynb)

**Engineering Report:** [BATTERY_DECISION_REPORT.md](https://github.com/drsidd10/physops/blob/main/reports/battery/BATTERY_DECISION_REPORT.md)

The study evaluates three cooling architectures for a synthetic 75 kWh battery system:

1. Forced-air cooling
2. Liquid cold-plate cooling
3. Dielectric immersion cooling

### Engineering Assessment

- Thermal performance and temperature uniformity
- Temperature-dependent ageing exposure
- Safety-informed constraints
- Degraded-cooling scenarios
- Cost, mass and auxiliary-energy trade-offs
- Monte Carlo uncertainty
- Requirements compliance and Pareto analysis

<img width="1344" height="756" alt="battery_architecture_tradeoff" src="https://github.com/user-attachments/assets/7934fe46-cfa0-4a90-99bc-0443a5463962" />

*Figure 2. Battery thermal-management architecture comparison.*

### Selected Results

| Metric | Forced Air | Liquid Cold Plate | Immersion |
|---|---:|---:|---:|
| Hot-load peak temperature | 81.10°C | 56.90°C | 50.89°C |
| Temperature spread | 3.16 K | 1.30 K | 0.81 K |
| Relative ageing index | 3.858 | 2.498 | 2.177 |
| Faulted peak temperature | 91.26°C | 62.01°C | 54.18°C |
| Assumed installed cost | £650 | £1,700 | £2,550 |

These results are based on synthetic engineering assumptions.

### Architecture Recommendation

**Liquid Cold Plate**

Under the declared study assumptions, liquid cold-plate cooling provides the lowest-cost feasible architecture while maintaining acceptable thermal performance.

Immersion provides stronger predicted thermal margins at higher assumed cost and mass.

Forced-air cooling provides the lowest implementation cost but fails demanding thermal conditions.

The recommendation is conditional on the implemented models and requirements.

---

## AI-Compute Cooling Study

**Notebook:** [02_compute_cooling_trade_study.ipynb](https://github.com/drsidd10/physops/blob/main/notebooks/02_compute_cooling_trade_study.ipynb)

**Engineering Report:** [COMPUTE_DECISION_REPORT.md](https://github.com/drsidd10/physops/blob/main/reports/compute/COMPUTE_DECISION_REPORT.md)

The study investigates cooling architecture selection for a synthetic **120 kW AI-compute rack**.

### Architectures

1. Enhanced air cooling
2. Direct-to-chip liquid cooling
3. Single-phase immersion cooling

### Engineering Assessment

- Junction-temperature performance
- 35°C and 45°C inlet-temperature scenarios
- Thermal and hydraulic considerations
- 20% coolant-flow imbalance
- Auxiliary-energy and cost trade-offs
- Monte Carlo uncertainty
- Sensitivity analysis
- Requirements compliance and architecture ranking

<img width="1344" height="756" alt="compute_cooling_architectures" src="https://github.com/user-attachments/assets/7699d481-b7ad-4ee9-b173-07e0e9ded666" />

*Figure 3. AI-compute cooling architecture comparison.*

### Engineering Decision

**Working preference: Direct-to-Chip Liquid Cooling**

Direct-to-chip liquid cooling is the leading architecture hypothesis because of its potential balance between targeted heat removal, cooling-system energy and implementation cost.

The final numerical recommendation requires confirmation against the executed flagship notebook's decision record.

---

## Uncertainty and Sensitivity

**Notebook:** [03_uncertainty_and_sensitivity.ipynb](https://github.com/drsidd10/physops/blob/main/notebooks/03_uncertainty_and_sensitivity.ipynb)

This notebook demonstrates uncertainty-aware decision screening across battery and compute cooling.

### Implemented Methods

- 6,000 Monte Carlo samples per domain
- Reproducible random sampling
- P05, P50 and P95 statistics
- Joint requirements compliance
- Cooling-fault sensitivity
- Spearman rank correlation
- Cost–thermal Pareto screening
- Conditional architecture recommendations
- Executable numerical verification

<img width="1344" height="756" alt="uncertainty_sensitivity" src="https://github.com/user-attachments/assets/bb374a23-f0ad-45da-b3cc-5d3c9e127f01" />

*Figure 4. Uncertainty propagation, sensitivity and architecture decision assurance.*

The notebook uses independent synthetic surrogate models.

Its results are not automatically equivalent to those of the two flagship engineering studies.

---

## Software Verification

PhysOps includes four automated testing layers.

| Layer | Purpose |
|---|---|
| Unit | Individual engineering components |
| Integration | Interactions between components |
| Verification | Numerical and engineering invariants |
| Acceptance | Public API integrity |

### Reported Verification Baseline

| Metric | Result |
|---|---:|
| Automated Tests | **179** |
| Tests Passed | **179** |
| Statement Coverage | **96%** |

These figures represent the previously reported tested repository revision and should be regenerated for the published version.

### Run Automated Tests

```powershell
python -m pytest tests -v --tb=short
```

### Generate Coverage

```powershell
python -m pytest tests --cov=physops --cov-report=term-missing --cov-report=html
```

### Open Coverage Report

```powershell
Start-Process .\htmlcov\index.html
```

**Verification evidence:** [tests/README.md](https://github.com/drsidd10/physops/blob/main/tests/README.md)

Software verification does not establish experimental physical-model accuracy or production qualification.

---

## Installation and Reproduction

### 1. Clone the Repository

```powershell
git clone https://github.com/drsidd10/physops.git
cd physops
```

### 2. Install Dependencies

```powershell
python -m pip install -e ".[dev]"
```

### 3. Run Tests

```powershell
python -m pytest tests -v
```

### 4. Execute the Notebooks

Open the `notebooks/` directory in VS Code or Jupyter.

Execute each notebook using **Restart Kernel → Run All**.

Recommended sequence:

1. [Battery Trade Study](https://github.com/drsidd10/physops/blob/main/notebooks/01_battery_trade_study.ipynb)
2. [Compute Cooling Trade Study](https://github.com/drsidd10/physops/blob/main/notebooks/02_compute_cooling_trade_study.ipynb)
3. [Uncertainty and Sensitivity](https://github.com/drsidd10/physops/blob/main/notebooks/03_uncertainty_and_sensitivity.ipynb)

Review the generated calculations, verification results and engineering decision records.

---

## Documentation

| Document | Purpose |
|---|---|
| [Product Vision](https://github.com/drsidd10/physops/blob/main/docs/PRODUCT_VISION.md) | Project purpose and intended contribution |
| [Objectives](https://github.com/drsidd10/physops/blob/main/docs/OBJECTIVES.md) | Engineering objectives |
| [Requirements](https://github.com/drsidd10/physops/blob/main/docs/REQUIREMENTS.md) | Requirements and compliance |
| [System Architecture](https://github.com/drsidd10/physops/blob/main/docs/SYSTEM_ARCHITECTURE.md) | Software and engineering architecture |
| [Risk Register](https://github.com/drsidd10/physops/blob/main/docs/RISK_REGISTER.md) | Engineering and publication risks |
| [Technical Debt](https://github.com/drsidd10/physops/blob/main/docs/TECHNICAL_DEBT.md) | Known limitations and deferred improvements |
| [Roadmap](https://github.com/drsidd10/physops/blob/main/docs/ROADMAP.md) | Development and publication status |
| [Changelog](https://github.com/drsidd10/physops/blob/main/CHANGELOG.md) | Project changes |

### Architecture Decision Records

1. [ADR-001: Domain-Neutral Architecture](https://github.com/drsidd10/physops/blob/main/docs/adr/ADR-001-domain-neutral-architecture.md)
2. [ADR-002: Battery and Compute Case Studies](https://github.com/drsidd10/physops/blob/main/docs/adr/ADR-002-battery-and-compute-case-studies.md)
3. [ADR-003: Reduced-Order Models](https://github.com/drsidd10/physops/blob/main/docs/adr/ADR-003-reduced-order-models.md)
4. [ADR-004: Public Data Only](https://github.com/drsidd10/physops/blob/main/docs/adr/ADR-004-public-data-only.md)
5. [ADR-005: Traceability-First Design](https://github.com/drsidd10/physops/blob/main/docs/adr/ADR-005-traceability-first-design.md)

---

## Limitations

PhysOps is a public engineering demonstrator, not a production-qualified simulation platform.

Current limitations include:

- Synthetic engineering inputs
- Reduced-order physical models
- Incomplete experimental validation
- Uncalibrated uncertainty distributions
- Independently implemented notebook and package models
- Simplified thermal-hydraulic relationships
- Illustrative ageing and cost models

### Verification Versus Validation

**Software Verification:** Establishes whether implemented software behaves consistently with defined requirements and numerical checks.

**Physical-Model Validation:** Establishes whether a model adequately represents physical reality within a defined operating envelope.

**Decision Assurance:** Connects requirements, calculations, uncertainty, verification evidence and architecture recommendations.

These are distinct engineering activities.

### AI-Generated Visuals

The four conceptual illustrations in this README are intended to be generated using **Google Gemini AI**.

They are not manually drawn by the project author and do not represent measured experimental data or validated simulation results.

All numerical engineering results originate from the executable PhysOps studies.

---

## Licence, Citation and Author

**Licence:** [MIT License](https://github.com/drsidd10/physops/blob/main/LICENSE)

**Citation:** [CITATION.cff](https://github.com/drsidd10/physops/blob/main/CITATION.cff)

**Contributing:** [CONTRIBUTING.md](https://github.com/drsidd10/physops/blob/main/CONTRIBUTING.md)

**Code of Conduct:** [CODE_OF_CONDUCT.md](https://github.com/drsidd10/physops/blob/main/CODE_OF_CONDUCT.md)

### Siddharth Kulkarni, PhD, MBA, CEng MIMechE

Senior Engineering and Systems Integration Leader

Battery Systems | Thermal Management | Product Development | Engineering Decision Assurance

Warwick, United Kingdom

[GitHub](https://github.com/drsidd10) | [LinkedIn](https://www.linkedin.com/in/drsidd10/)

---

**PhysOps: Connecting engineering requirements, physical models, 
