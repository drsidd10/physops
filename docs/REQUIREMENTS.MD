# PhysOps | Engineering Requirements

**Document Type:** Engineering Requirements and Compliance Framework  
**Scope:** Battery Systems and AI-Compute Cooling  
**Status:** Implemented requirements framework with documented integration limitations  
**Author:** Siddharth Kulkarni, PhD, MBA, CEng MIMechE

---

## 1. Requirement Philosophy

Requirements define what constitutes an acceptable engineering solution.

PhysOps evaluates engineering architectures against explicit requirements before generating recommendations.

The purpose is to establish a transparent relationship between:

- Engineering objectives
- Operating conditions
- Model assumptions
- Calculated performance
- Requirements compliance
- Verification evidence
- Architecture decisions

Requirements are treated as engineering decision criteria rather than documentation alone.

**A preferred architecture must be justified against the declared requirements and supporting evidence.**

---

## 2. Requirement Categories

### Thermal

Thermal-performance constraints and operating limits.

Examples include:

- Maximum operating temperature
- Junction-temperature limits
- Temperature uniformity
- Thermal operating margins
- Cooling capability

### Ageing

Degradation and durability considerations.

Examples include:

- Temperature-dependent ageing exposure
- Relative degradation indicators
- Operating-condition sensitivity

Current ageing indicators are illustrative and do not constitute experimentally calibrated lifetime predictions.

### Safety

Safety-informed operating constraints.

Examples include:

- Maximum allowable temperatures
- Degraded-cooling scenarios
- Fault-related thermal margins
- Operating-limit exceedances

Safety-informed screening does not establish functional safety certification or compliance with ISO 26262.

### Cost

Commercial and implementation constraints.

Examples include:

- Cooling-system implementation cost
- Architecture cost comparisons
- Cost-related decision objectives

Current demonstrator costs are synthetic assumptions rather than supplier quotations.

### Efficiency

Energy-consumption considerations.

Examples include:

- Auxiliary electrical power
- Cooling-system energy consumption
- Pumping and fan power
- Architecture efficiency comparisons

### Decision

Requirements supporting architecture comparison.

Examples include:

- Feasibility screening
- Engineering constraints
- Pareto dominance
- Multi-objective ranking
- Architecture recommendation

### Evidence

Requirements supporting traceability and governance.

Examples include:

- Requirement identification
- Model-output traceability
- Compliance evidence
- Verification results
- Decision records

---

## 3. Requirement Structure

A requirement should define the following information where applicable:

| Field | Purpose |
|---|---|
| ID | Unique requirement identifier |
| Title | Concise requirement name |
| Category | Engineering requirement classification |
| Description | Required engineering behaviour or performance |
| Metric | Measurable engineering output |
| Operator | Comparison relationship |
| Target | Acceptance threshold |
| Unit | Physical or numerical unit |
| Priority | Relative importance |
| Rationale | Engineering justification |

The authoritative field structure for executable requirements is defined by the corresponding PhysOps implementation.

Not every descriptive field is necessarily represented in every current software object.

### Requirement Quality

Engineering requirements should be:

1. Unambiguous.
2. Measurable where applicable.
3. Traceable to an engineering objective.
4. Associated with defined operating conditions.
5. Consistent with model outputs and units.
6. Supported by appropriate verification evidence.
7. Explicit about assumptions and limitations.

---

## 4. Requirement Assessment Workflow

The intended PhysOps assessment workflow is:

**Engineering Requirement**

↓

**Defined Operating Scenario**

↓

**Physics-Based Model**

↓

**Calculated Engineering Metric**

↓

**Compliance Assessment**

↓

**Verification Evidence**

↓

**Architecture Trade Study**

↓

**Traceable Decision Record**

The current repository demonstrates this methodology through reusable package components and executable notebooks.

Some notebook workflows are implemented independently of the reusable package.

Therefore, a common methodology does not imply complete software integration.

---

## 5. Requirement Evaluation

Requirements are evaluated by comparing calculated engineering metrics with defined acceptance criteria.

Supported comparison concepts include:

- Less than
- Less than or equal to
- Greater than
- Greater than or equal to
- Equality
- Boolean compliance

The exact operators supported by the software are governed by the implemented requirements evaluator.

### Numerical Margin

For an upper-bound requirement:

**Margin = Limit − Calculated Value**

For a lower-bound requirement:

**Margin = Calculated Value − Limit**

A positive margin indicates compliance when the associated requirement uses the corresponding inclusive comparison.

A negative margin indicates non-compliance.

Strict inequalities and equality requirements require their own defined treatment.

Margins must retain consistent engineering units.

---

## 6. Compliance States

### Pass

The calculated engineering metric satisfies the declared requirement.

### Fail

The calculated engineering metric does not satisfy the declared requirement.

### Missing or Unevaluable Evidence

A requirement cannot be evaluated when its required metric or supporting information is unavailable.

Missing evidence must not be interpreted as compliance.

### Margin

The numerical distance between calculated performance and the acceptance boundary, where meaningful.

Margin is an assessment quantity rather than an independent compliance state.

---

## 7. Battery Architecture Requirements

### Primary Executable Study

`notebooks/01_battery_trade_study.ipynb`

The battery study evaluates:

- Forced-air cooling
- Liquid cold-plate cooling
- Dielectric immersion cooling

### Requirement Categories

| Category | Engineering Objective | Evidence |
|---|---|---|
| Thermal | Evaluate operating temperatures | Thermal scenario results |
| Uniformity | Assess temperature differences | Zone-temperature spread |
| Ageing | Compare relative thermal ageing exposure | Arrhenius exposure indicator |
| Safety | Evaluate thermal operating limits | Temperature margins |
| Fault | Assess degraded cooling | Faulted thermal results |
| Efficiency | Compare auxiliary energy | Power and energy calculations |
| Cost | Compare implementation assumptions | Cost assessment |
| Mass | Compare cooling-system mass | Architecture comparison |

### Requirement Identifiers

The battery decision record references:

- BAT-THM-001
- BAT-THM-002
- BAT-SAF-001
- BAT-FLT-001
- BAT-AGE-001
- BAT-EFF-001
- BAT-CST-001
- BAT-MAS-001

The exact requirement definitions, operators and acceptance thresholds remain those declared in the executable study.

This document does not introduce replacement thresholds.

### Engineering Boundary

The battery study uses synthetic inputs and reduced-order physical models.

Its results support architecture screening and demonstration of the decision-assurance methodology.

They do not establish experimentally validated battery performance or safety certification.

---

## 8. Compute Cooling Requirements

### Primary Executable Study

`notebooks/02_compute_cooling_trade_study.ipynb`

The compute study evaluates:

- Enhanced air cooling
- Direct-to-chip liquid cooling
- Single-phase immersion cooling

### Requirement Categories

| Category | Engineering Objective | Evidence |
|---|---|---|
| Thermal | Evaluate junction-temperature performance | Thermal assessment |
| Operating Conditions | Assess elevated inlet temperatures | 35°C and 45°C scenarios |
| Hydraulic | Evaluate cooling-system behaviour | Flow and pressure assumptions |
| Fault | Assess degraded coolant distribution | 20% flow-imbalance scenario |
| Efficiency | Compare auxiliary-energy consumption | Energy assessment |
| Cost | Compare implementation assumptions | Cost model |
| Uncertainty | Evaluate robustness | Monte Carlo results |
| Decision | Support architecture selection | Pareto and weighted ranking |

The authoritative compute requirement identifiers, metrics, operators and limits are defined in the flagship notebook's `REQUIREMENTS` table.

### Engineering Boundary

The compute study provides a reduced-order architecture assessment.

Its hydraulic assumptions, thermal predictions and uncertainty distributions require independent validation before being used for production engineering decisions.

---

## 9. Cross-Domain Uncertainty Requirements

### Executable Study

`notebooks/03_uncertainty_and_sensitivity.ipynb`

The third notebook demonstrates a common uncertainty and decision-screening methodology.

Its principal assessment objectives include:

- Reproducible sampling
- Defined parameter distributions
- P05, P50 and P95 statistics
- Joint requirements compliance
- Cooling-fault sensitivity
- Global sensitivity analysis
- Pareto screening
- Conditional architecture selection

The notebook uses standalone reduced-order surrogate models.

Its requirements and thresholds are illustrative screening criteria.

They are not automatically equivalent to the requirement baselines in the two flagship domain notebooks.

The study does not constitute verification of a fully integrated PhysOps uncertainty engine.

---

## 10. Requirements Traceability

The intended traceability chain is:

**Requirement ID → Operating Scenario → Model Output → Compliance Result → Verification Evidence → Architecture Decision**

A defensible engineering recommendation should identify:

1. The applicable requirement.
2. Its acceptance criterion.
3. The evaluated architecture.
4. The operating scenario.
5. The calculated engineering metric.
6. The compliance result.
7. The supporting verification evidence.
8. The decision rationale.

Traceability supports engineering transparency and reproducibility.

However, traceability alone does not establish the physical accuracy of the underlying model.

---

## 11. Verification Evidence

Requirements compliance should be supported by appropriate evidence.

### Software Verification

Examples include:

- Unit tests
- Integration tests
- Input-validation tests
- Numerical consistency checks
- Engineering-invariant tests
- Public API acceptance tests

### Engineering Model Verification

Examples include:

- Analytical benchmarks
- Energy-balance checks
- Dimensional consistency
- Monotonicity checks
- Fault-directionality checks
- Numerical convergence assessment

### Physical-Model Validation

Examples include:

- Experimental measurements
- Independent reference datasets
- Validated simulation benchmarks
- Quantified prediction errors
- Defined operating envelopes

These three evidence categories must not be treated as interchangeable.

Passing software tests does not establish experimental model validity.

---

## 12. Requirements and Decision Governance

Requirements should remain consistent across:

- Engineering objectives
- Executable studies
- Compliance calculations
- Verification evidence
- Engineering reports
- Architecture recommendations

When a requirement changes, the affected calculations and decision evidence should be reviewed.

Changes to acceptance limits must not be introduced silently through documentation updates.

The executable study remains authoritative for its implemented requirement baseline.

---

## 13. Known Limitations

Current limitations include:

1. Some notebook requirement evaluations are independently implemented.
2. Notebook and reusable package models are not fully reconciled.
3. Physical-model validation remains incomplete.
4. Synthetic uncertainty distributions are not empirically calibrated.
5. Some engineering evidence remains illustrative.
6. Complete end-to-end automated traceability is not established across every repository component.
7. Requirements compliance does not imply production qualification or safety certification.

These limitations are documented in:

`docs/TECHNICAL_DEBT.md`

---

## 14. Reproducibility

Requirements evidence can be reviewed through:

- `notebooks/01_battery_trade_study.ipynb`
- `notebooks/02_compute_cooling_trade_study.ipynb`
- `notebooks/03_uncertainty_and_sensitivity.ipynb`
- `reports/battery/BATTERY_DECISION_REPORT.md`
- `reports/compute/COMPUTE_DECISION_REPORT.md`
- `tests/`

The notebooks contain the principal executable engineering studies.

The reports document engineering interpretations and decisions.

The tests provide software-verification evidence.

---

## 15. Engineering Principle

Requirements define acceptable engineering performance.

Models estimate engineering behaviour.

Verification checks implemented calculations.

Validation establishes whether models adequately represent physical reality.

Decision assurance connects these elements through transparent, reproducible evidence.

**A PhysOps architecture recommendation is defensible only to the extent supported by its declared requirements, assumptions, models and verification evidence.**
