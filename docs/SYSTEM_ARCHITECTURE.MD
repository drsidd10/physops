# PhysOps | System Architecture

**Document Type:** Software and Engineering System Architecture  
**Architecture Status:** Implemented foundation with documented limitations  
**Scope:** Battery systems and AI-compute cooling  
**Author:** Siddharth Kulkarni, PhD, MBA, CEng MIMechE

---

## 1. Architecture Overview

PhysOps is an engineering decision-assurance platform for physical systems.

Its purpose is to connect physics-based engineering models, requirements traceability, verification evidence, uncertainty assessment and architecture trade studies into a transparent and reproducible decision workflow.

PhysOps is designed around a domain-neutral engineering methodology rather than a single physical application.

The current implementation demonstrates this approach through:

1. Battery thermal-management architecture assessment.
2. AI-compute cooling architecture assessment.

Both studies address the same underlying engineering challenge:

**How can competing physical-system architectures be compared using explicit requirements, reproducible calculations, uncertainty and verification evidence?**

---

## 2. Architecture Principles

PhysOps follows five established architectural decisions.

| Principle | Description | ADR |
|---|---|---|
| Domain Neutrality | Reusable engineering decision concepts are separated from physical domains | ADR-001 |
| Demonstrator-Based Development | Battery and compute cooling provide representative engineering applications | ADR-002 |
| Reduced-Order Modelling | Transparent engineering models support early architecture screening | ADR-003 |
| Public and Synthetic Data | No proprietary industrial data is required | ADR-004 |
| Traceability First | Engineering decisions should remain connected to requirements and evidence | ADR-005 |

These principles govern the repository's intended architecture.

They do not imply that every capability has been fully integrated into a single production software engine.

---

## 3. Logical Engineering Workflow

The PhysOps decision-assurance methodology follows:

**Engineering Problem**

↓

**Requirements and Constraints**

↓

**Architecture Alternatives**

↓

**Operating Scenarios**

↓

**Physics-Based Assessment**

↓

**Verification Evidence**

↓

**Uncertainty and Sensitivity**

↓

**Multi-Objective Trade Study**

↓

**Architecture Decision**

↓

**Traceable Decision Record**

The workflow is implemented through a combination of reusable package components and standalone engineering notebooks.

---

## 4. Software Architecture

PhysOps separates domain-specific engineering calculations from reusable decision concepts.

### 4.1 Engineering Domains

**Battery Systems**

The battery domain addresses:

- Battery architecture definitions
- Thermal performance
- Cooling effectiveness
- Temperature uniformity
- Ageing indicators
- Safety-informed constraints
- Cost and mass assessment

**Compute Cooling**

The compute domain addresses:

- Compute architecture definitions
- Thermal resistance
- Junction-temperature assessment
- Cooling-system performance
- Operating margins
- Cost assessment

The two domains use different physical assumptions and models.

They are not treated as physically interchangeable.

### 4.2 Requirements and Verification

The requirements layer supports:

- Requirement definitions
- Comparison operators
- Numerical margins
- Compliance evaluation
- Compliance summaries
- Requirements-to-evidence relationships

This layer provides a common structure for evaluating engineering outputs against defined constraints.

### 4.3 Decision Engineering

The decision layer supports engineering decision concepts including:

- Objectives
- Constraints
- Pareto dominance
- Architecture ranking
- Sensitivity result structures
- Uncertainty result structures

The current uncertainty package defines result data structures.

It does not yet provide a fully integrated production Monte Carlo engine.

---

## 5. Repository Architecture

The repository is organised around the following principal components.

| Component | Responsibility |
|---|---|
| `src/physops/` | Reusable Python package |
| `tests/` | Automated software verification |
| `notebooks/` | Executable engineering demonstrators |
| `reports/` | Engineering findings and decision evidence |
| `docs/` | Requirements, architecture, risks and governance |
| `assets/` | Engineering figures and verification screenshots |
| `data/synthetic/` | Synthetic study inputs where separately stored |
| `.github/workflows/` | Optional automated repository verification |

The repository deliberately excludes a separate examples framework.

The three notebooks provide the primary executable demonstrations.

---

## 6. Engineering Demonstrators

### 6.1 Battery Architecture Trade Study

**Notebook:** `01_battery_trade_study.ipynb`

The battery demonstrator evaluates:

- Forced-air cooling
- Liquid cold-plate cooling
- Dielectric immersion cooling

Its principal capabilities include:

- Three-zone thermal assessment
- Operating-scenario comparison
- Temperature uniformity
- Arrhenius ageing exposure
- Cooling-fault assessment
- Cost and auxiliary-energy trade-offs
- Monte Carlo uncertainty
- Pareto screening
- Requirements compliance
- Traceable decision recording

The current study recommends liquid cold-plate cooling under its declared synthetic assumptions.

### 6.2 Compute Cooling Trade Study

**Notebook:** `02_compute_cooling_trade_study.ipynb`

The compute demonstrator evaluates:

- Enhanced air cooling
- Direct-to-chip liquid cooling
- Single-phase immersion cooling

The study considers:

- A synthetic 120 kW rack
- 35°C and 45°C inlet conditions
- Reduced-order thermal modelling
- Cooling-system energy
- Hydraulic assumptions
- 20% flow imbalance
- Requirements compliance
- Monte Carlo uncertainty
- Sensitivity analysis
- Pareto and weighted decision assessment

The final numerical architecture recommendation remains governed by the executed notebook.

### 6.3 Cross-Domain Uncertainty and Sensitivity

**Notebook:** `03_uncertainty_and_sensitivity.ipynb`

The third notebook demonstrates a common uncertainty and decision-screening methodology across the battery and compute domains.

It includes:

- Reproducible synthetic sampling
- Monte Carlo uncertainty propagation
- P05, P50 and P95 statistics
- Joint requirements compliance
- Cooling-fault sensitivity
- Spearman rank sensitivity analysis
- Cost–thermal Pareto screening
- Conditional architecture recommendations
- Executable numerical verification

This notebook uses standalone reduced-order surrogate models.

It is not a direct execution of the two flagship notebooks or the reusable package's uncertainty module.

---

## 7. Implementation Boundaries

A central architectural distinction is maintained between:

**Reusable software components**

and

**Standalone engineering demonstrations.**

The reusable package provides common engineering abstractions and selected domain assessment capabilities.

The notebooks demonstrate broader engineering workflows, including uncertainty propagation and architecture trade studies.

Some notebook calculations are independently implemented rather than executed through shared package APIs.

Consequently:

- Common methodology does not imply identical physical models.
- Notebook results are not automatically package-validation evidence.
- Passing package tests does not validate standalone notebook physics.
- Independent notebook implementations must be reconciled before claiming numerical equivalence.
- Physical-model validation requires evidence beyond software execution.

This distinction is intentional and documented.

---

## 8. Requirements and Evidence Traceability

PhysOps uses requirements as explicit engineering decision criteria.

A traceable decision should identify:

1. The engineering requirement.
2. Its acceptance criterion.
3. The operating scenario.
4. The assessed architecture.
5. The calculated engineering metric.
6. The compliance result.
7. The supporting verification evidence.
8. The resulting decision.

The objective is to make engineering decisions reproducible and open to technical review.

Traceability data structures alone do not establish complete verification coverage.

---

## 9. Verification Architecture

The automated test suite is organised into four layers.

| Layer | Purpose |
|---|---|
| Unit | Individual software components |
| Integration | Interactions between assessment and requirements components |
| Verification | Selected physical and numerical invariants |
| Acceptance | Public API integrity |

### Reported Software Verification Baseline

- 179 automated tests passed
- 96% statement coverage

These figures describe the previously reported tested repository revision.

They must be regenerated following implementation changes.

### Verification Boundary

Automated testing establishes evidence for implemented software behaviour.

It does not independently establish:

- Experimental physical accuracy
- Complete branch coverage
- Absence of defects
- Production reliability
- Functional safety certification
- Physical-model qualification

---

## 10. Uncertainty Architecture

PhysOps distinguishes three levels of uncertainty capability.

### Level 1: Result Structures

Reusable data structures support representation of uncertainty outputs.

### Level 2: Notebook-Level Propagation

The engineering notebooks demonstrate sampling, statistical analysis and decision robustness using declared assumptions.

### Level 3: Integrated Uncertainty Engine

A reusable uncertainty engine integrated directly with the domain assessment packages remains deferred.

The current repository must not be described as having completed Level 3.

The standalone uncertainty notebook demonstrates the methodology without claiming that integration.

---

## 11. Decision Architecture

Engineering architecture selection follows a consistent logical sequence.

### Requirements Screening

Determine whether each alternative satisfies mandatory engineering constraints.

### Multi-Objective Comparison

Compare feasible architectures across relevant engineering objectives.

### Pareto Screening

Identify alternatives that are not dominated across the selected objectives.

### Uncertainty Review

Evaluate whether uncertain assumptions materially influence compliance or architecture ranking.

### Decision Record

Document:

- Selected architecture
- Decision criteria
- Assumptions
- Verification evidence
- Uncertainty results
- Trade-offs
- Known limitations

The resulting decision remains conditional on the model and evidence used.

---

## 12. Data Architecture

PhysOps uses public and synthetic information.

The current demonstrators use explicitly declared synthetic engineering assumptions.

No proprietary Jaguar Land Rover, supplier or employer data is required.

Where data is generated synthetically, its origin, units, distributions and limitations should be documented.

Synthetic data is appropriate for demonstrating software methods and engineering workflows.

It must not be represented as measured experimental evidence.

---

## 13. Reproducibility

Reproducibility is supported through:

- Version-controlled Python source
- Declared dependencies
- Executable notebooks
- Fixed random seeds where applicable
- Automated software tests
- Documented engineering assumptions
- Requirements identifiers
- Decision records
- Published limitations

A reproducible calculation is not necessarily a physically validated calculation.

Both distinctions must remain explicit.

---

## 14. Known Architectural Limitations

Current limitations include:

1. Independent notebook and package model implementations.
2. Incomplete physical-model validation.
3. Simplified battery thermal and ageing models.
4. Simplified compute thermal-hydraulic models.
5. Incomplete integrated uncertainty propagation.
6. Uncalibrated synthetic probability distributions.
7. Limited fault-response validation.
8. Incomplete experimental benchmarking.
9. Outstanding package test-coverage gaps.
10. No production deployment or safety qualification.

These limitations are tracked in:

`docs/TECHNICAL_DEBT.md`

---

## 15. Architecture Evolution

Future development, if justified by engineering requirements, may include:

- Improved physical-model validation
- Notebook-to-package model reconciliation
- Integrated uncertainty propagation
- Expanded verification evidence
- Improved decision robustness

These activities are not prerequisites for demonstrating the current engineering decision-assurance methodology.

The project does not require additional engineering domains, AI models, digital-twin infrastructure or separate repositories for its present publication scope.

---

## 16. Architecture Decision Records

The architecture is governed by:

- ADR-001: Domain-Neutral Architecture
- ADR-002: Battery and Compute Case Studies
- ADR-003: Reduced-Order Models
- ADR-004: Public Data Only
- ADR-005: Traceability-First Design

These decisions remain applicable.

No additional ADR is required solely to document the completion of notebooks, reports or testing activities.

---

## 17. Engineering Conclusion

PhysOps provides a reusable software foundation and a consistent engineering decision-assurance methodology demonstrated across battery thermal management and AI-compute cooling.

Its principal contribution is the structured connection between physical-system assessment, engineering requirements, verification evidence, uncertainty and architecture decisions.

The current implementation demonstrates this methodology through executable software and synthetic engineering studies.

The distinction between demonstrated software behaviour and physically validated engineering predictions remains explicit.

**PhysOps prioritises transparent, reproducible and defensible engineering decisions over unsupported claims of model completeness or production readiness.**
