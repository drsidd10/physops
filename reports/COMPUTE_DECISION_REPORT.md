# PhysOps | AI-Compute Cooling Architecture Decision Report

**Study ID:** PHY-CMP-120KW-001  
**Decision ID:** DEC-CMP-001  
**Study Type:** Requirements-driven architecture trade study  
**Classification:** Public synthetic engineering demonstrator  
**Status:** Implemented; final numerical decision reconciliation outstanding  
**Author:** Siddharth Kulkarni, PhD, MBA, CEng MIMechE

---

## 1. Executive Summary

This study investigates cooling architecture selection for a synthetic 120 kW AI-compute rack.

The objective is to demonstrate how physics-based reduced-order modelling, engineering requirements, verification evidence, uncertainty quantification, fault analysis and multi-objective trade studies can support transparent and reproducible architecture decisions.

Three cooling architectures are assessed:

1. Enhanced air cooling
2. Direct-to-chip liquid cooling
3. Single-phase immersion cooling

The study evaluates thermal performance, cooling-system energy, implementation cost and operating resilience under elevated inlet temperatures and degraded coolant-flow conditions.

The principal operating cases include 35°C and 45°C inlet-temperature conditions and a 20% coolant-flow imbalance.

**Direct-to-chip liquid cooling is the working preferred architecture**, reflecting the intended balance between thermal performance, energy consumption and implementation cost.

The final architecture selection remains subject to reconciliation with the executed flagship notebook's feasibility assessment, Pareto analysis and weighted decision record.

The study demonstrates an engineering decision-assurance methodology, not an experimentally validated cooling-system design.

---

## 2. Engineering Context

High-density AI-compute infrastructure presents a complex thermal-management problem.

As rack power density increases, cooling-system architecture must address several interacting requirements:

- Semiconductor junction-temperature limits
- Thermal resistance between heat sources and coolant
- Coolant inlet-temperature constraints
- Cooling-system energy consumption
- Coolant-flow distribution
- Hydraulic pressure losses
- Pumping and auxiliary power
- Cooling-system cost
- Integration complexity
- Performance under degraded operating conditions

An architecture with the lowest predicted junction temperature is not necessarily the most appropriate solution.

The preferred architecture must satisfy mandatory requirements while balancing technical performance, cost, energy consumption and robustness.

PhysOps addresses this through a traceable engineering decision workflow.

---

## 3. Study Objectives

The study has six principal objectives:

1. Compare three cooling architectures using consistent engineering assumptions.
2. Evaluate thermal performance at representative operating conditions.
3. Assess sensitivity to elevated coolant inlet temperature.
4. Investigate the consequences of a 20% coolant-flow imbalance.
5. Quantify uncertainty and evaluate architecture robustness.
6. Produce a reproducible architecture recommendation supported by requirements and verification evidence.

The study is deliberately limited to early-stage engineering architecture screening.

---

## 4. Architecture Alternatives

| Architecture | Principal Advantage | Principal Limitation |
|---|---|---|
| Enhanced Air | Familiar infrastructure and comparatively simple integration | Limited thermal capability at high rack power density |
| Direct-to-Chip Liquid | Targeted heat removal and potential auxiliary-energy advantages | Cold-plate, hydraulic and coolant-distribution complexity |
| Single-Phase Immersion | Strong thermal coupling and high-density cooling potential | Fluid management, maintenance and integration considerations |

These characteristics describe engineering trade-offs rather than experimentally demonstrated rankings.

The final comparison depends on the declared model parameters and requirements.

---

## 5. Operating Scenarios

The flagship study investigates the following conditions.

| Scenario | Description | Engineering Purpose |
|---|---|---|
| Nominal | Reference operating condition | Establish baseline performance |
| Warm Water | 35°C inlet condition | Evaluate elevated cooling-boundary temperature |
| High Inlet Temperature | 45°C inlet condition | Assess reduced thermal margin |
| Flow Imbalance | 20% coolant-flow imbalance | Investigate degraded cooling |
| Uncertainty | Sampled operating and model parameters | Assess robustness of architecture selection |

The 20% flow-imbalance condition is a synthetic fault assumption.

It does not represent a measured failure frequency or validated worst-case condition.

---

## 6. Thermal Assessment

### 6.1 Modelling Approach

The flagship notebook uses reduced-order thermal relationships to estimate architecture performance.

The governing engineering relationships consider:

- Applied thermal load
- Effective thermal resistance
- Coolant or cooling-boundary temperature
- Junction-temperature response
- Remaining thermal margin

A representative thermal-resistance relationship is:

**Tjunction = Tboundary + Q × Reffective**

Where:

- Tjunction = predicted junction temperature
- Tboundary = relevant cooling-boundary temperature
- Q = heat load associated with the resistance network
- Reffective = effective thermal resistance

The exact thermal-network implementation remains defined by the executable flagship notebook.

### 6.2 Engineering Interpretation

The following physical relationships are expected:

- Increasing cooling-boundary temperature increases predicted junction temperature.
- Increasing effective thermal resistance reduces thermal margin.
- Reduced cooling effectiveness can increase junction temperature.
- Architecture feasibility depends on satisfying the declared temperature constraints.

These relationships support numerical verification but do not establish experimental accuracy.

---

## 7. Thermal-Hydraulic Considerations

Liquid-cooling architecture assessment requires consideration of thermal and hydraulic performance.

Relevant quantities include:

- Coolant mass-flow rate
- Coolant volumetric-flow rate
- Coolant specific heat capacity
- Coolant temperature rise
- Pressure drop
- Hydraulic pumping power
- Pump efficiency
- Cold-plate thermal resistance

Two fundamental relationships are:

**Heat transfer:**

Q = ṁ × cp × ΔT

**Hydraulic power:**

Phydraulic = Δp × V̇

Where:

- ṁ = coolant mass-flow rate
- cp = coolant specific heat capacity
- ΔT = coolant temperature rise
- Δp = pressure difference
- V̇ = volumetric-flow rate

These equations provide independent physical consistency checks.

Their inclusion does not imply that the reusable PhysOps compute package currently implements a fully coupled thermal-hydraulic solver.

Detailed hydraulic verification remains outstanding.

---

## 8. Cooling-Fault Assessment

The study considers a 20% coolant-flow imbalance.

The objective is to investigate whether an architecture that satisfies nominal thermal requirements retains sufficient performance under degraded coolant distribution.

The assessment considers:

1. Change in predicted junction temperature.
2. Reduction in thermal margin.
3. Requirements compliance.
4. Architecture sensitivity.
5. Potential changes in decision ranking.

A nominally compliant architecture may become unsuitable under degraded operation.

Consequently, architecture selection must consider faulted performance rather than nominal temperature alone.

The fault analysis does not establish operational reliability, diagnostic coverage or safety certification.

---

## 9. Auxiliary Energy and Cost

Cooling-system architecture influences both implementation cost and operating energy.

### 9.1 Cost Considerations

The comparative assessment considers synthetic assumptions associated with:

- Cooling hardware
- Liquid distribution equipment
- Cold plates or immersion systems
- Pumps and heat exchangers
- Integration complexity
- Maintenance requirements

These are architecture-screening assumptions rather than supplier quotations.

### 9.2 Energy Considerations

Auxiliary-energy assessment considers cooling-related electrical consumption.

For constant auxiliary power:

**Annual auxiliary energy (MWh) = Auxiliary power (kW) × 8.76**

This assumes continuous operation for 8,760 hours annually.

The result represents auxiliary electrical energy, not total rack energy or facility PUE.

### 9.3 Engineering Trade-Off

Enhanced air cooling may reduce integration complexity but faces thermal constraints at high rack power density.

Direct-to-chip liquid cooling offers a potentially favourable balance between targeted heat removal and auxiliary-energy consumption.

Immersion cooling may provide additional thermal capability but introduces different cost and operational considerations.

The actual ranking must follow the executed model results.

---

## 10. Uncertainty Quantification

The flagship notebook includes Monte Carlo analysis to investigate the influence of uncertain engineering parameters.

The uncertainty assessment considers distributions of model inputs and resulting thermal performance.

Principal outputs include:

- P05 junction temperature
- P50 junction temperature
- P95 junction temperature
- Requirements compliance probability
- Thermal-margin robustness
- Architecture ranking

The analysis distinguishes nominal compliance from performance under uncertain conditions.

### Interpretation

A design satisfying a nominal thermal limit may have insufficient margin under unfavourable operating conditions.

P95 temperature provides a useful screening metric.

However, calculated probabilities remain conditional on the assumed distributions and model structure.

They must not be interpreted as measured field reliability.

---

## 11. Sensitivity Analysis

Sensitivity analysis identifies which assumptions most strongly influence predicted thermal performance.

Relevant variables include:

- Inlet temperature
- Effective thermal resistance
- Thermal load
- Coolant-flow distribution
- Hydraulic losses
- Auxiliary power
- Implementation cost

Sensitivity analysis supports decisions about:

1. Which parameters require improved measurement.
2. Which assumptions dominate uncertainty.
3. Which architecture is most vulnerable to operating changes.
4. Where additional model fidelity would provide value.
5. Whether the preferred architecture is sensitive to uncertain inputs.

The numerical ranking of sensitivity drivers remains governed by the executed notebook.

---

## 12. Requirements Compliance

PhysOps evaluates architecture feasibility against explicitly defined engineering requirements.

| Requirement Category | Objective | Evidence |
|---|---|---|
| Thermal Performance | Satisfy junction-temperature limits | Thermal assessment |
| Operating Conditions | Evaluate 35°C and 45°C cases | Scenario results |
| Hydraulic Performance | Assess cooling-system behaviour | Thermal-hydraulic calculations |
| Fault Response | Evaluate 20% flow imbalance | Fault analysis |
| Energy | Compare auxiliary consumption | Energy calculations |
| Cost | Compare implementation assumptions | Cost model |
| Uncertainty | Evaluate robustness | Monte Carlo results |
| Decision | Support architecture selection | Decision record |

The exact requirement identifiers, limits and comparison operators are maintained in the flagship notebook's requirements table.

No additional acceptance criteria are introduced by this report.

---

## 13. Pareto and Multi-Objective Assessment

Architecture selection follows a structured process.

### Stage 1: Feasibility Screening

Architectures are assessed against mandatory engineering requirements.

Non-compliant alternatives are excluded from the feasible decision set.

### Stage 2: Pareto Screening

Feasible alternatives are evaluated against competing objectives.

A Pareto-efficient architecture cannot be improved in one selected objective without deterioration in another.

### Stage 3: Weighted Ranking

The flagship notebook applies its disclosed objective weights to rank feasible alternatives.

### Stage 4: Robustness Assessment

The preferred architecture is reviewed against uncertainty and degraded operating conditions.

### Stage 5: Decision Record

The final recommendation is documented with:

- Selected architecture
- Engineering assumptions
- Requirements evidence
- Thermal performance
- Fault response
- Uncertainty results
- Cost and energy trade-offs
- Known limitations

This process enables the engineering recommendation to be reproduced and challenged.

---

## 14. Architecture Decision

**Decision ID:** DEC-CMP-001

### Working Preference: Direct-to-Chip Liquid Cooling

Direct-to-chip liquid cooling is the leading architecture hypothesis because it offers a potentially favourable balance of:

- Targeted thermal management
- High-density cooling capability
- Auxiliary-energy consumption
- System integration
- Implementation cost

### Alternative 1: Enhanced Air

Enhanced air cooling provides a useful baseline but may be constrained by the thermal demands of the 120 kW rack.

### Alternative 2: Single-Phase Immersion

Immersion cooling may provide stronger thermal performance but introduces different cost, maintenance and integration assumptions.

### Decision Status

**Final numerical selection pending reconciliation.**

The executed `DEC-CMP-001` decision record is authoritative.

The final architecture must satisfy the notebook's hard constraints and decision-ranking methodology.

The working preference must not override a different result produced by the executed model.

---

## 15. Engineering Verification

The study's verification evidence should establish:

| Verification Activity | Purpose |
|---|---|
| Thermal calculation consistency | Check numerical implementation |
| Energy-balance consistency | Assess conservation relationships |
| Thermal-resistance verification | Confirm units and model behaviour |
| Flow conversion | Check hydraulic quantities |
| Pumping-power consistency | Check pressure-flow relationships |
| Temperature monotonicity | Verify expected thermal response |
| Fault directionality | Confirm degraded cooling does not improve performance artificially |
| Requirements evaluation | Verify pass/fail classification |
| Monte Carlo reproducibility | Confirm deterministic sampling |
| Pareto verification | Confirm correct dominance logic |

These checks provide software and numerical verification where implemented and passed.

They do not establish physical-model validation.

---

## 16. Limitations

The principal limitations are:

1. Synthetic architecture parameters.
2. Reduced-order thermal modelling.
3. Unvalidated cold-plate thermal-resistance assumptions.
4. Simplified hydraulic representation.
5. Limited coolant-flow distribution modelling.
6. Synthetic fault assumptions.
7. Uncalibrated uncertainty distributions.
8. Illustrative implementation costs.
9. No experimental junction-temperature correlation.
10. No production hardware qualification.

The reusable PhysOps compute package and flagship notebook also contain different modelling formulations.

Their outputs must not be presented as interchangeable without explicit reconciliation.

---

## 17. Outstanding Engineering Validation

Future validation should prioritise:

- Independent thermal benchmarks
- Supplier cold-plate performance data
- Coolant energy-balance verification
- Pressure-drop and pumping-power validation
- Flow-distribution assessment
- Temperature-dependent coolant properties
- Transient fault-response analysis
- Experimental junction-temperature comparison
- Cost-model validation
- Notebook-to-package consistency

These activities are documented technical debt.

They do not prevent publication of a clearly labelled synthetic architecture-screening demonstrator.

---

## 18. Reproducibility and Evidence

### Primary Executable Study

`notebooks/02_compute_cooling_trade_study.ipynb`

### Supporting Uncertainty Demonstrator

`notebooks/03_uncertainty_and_sensitivity.ipynb`

### Technical Debt

`docs/TECHNICAL_DEBT.md`

### Reproduction Procedure

1. Install the repository's documented dependencies.
2. Open the flagship compute notebook.
3. Restart the Python kernel.
4. Execute all cells.
5. Confirm successful numerical verification.
6. Inspect the requirements compliance results.
7. Review nominal and faulted thermal performance.
8. Inspect Monte Carlo and sensitivity outputs.
9. Review Pareto screening and weighted ranking.
10. Confirm the final `DEC-CMP-001` decision record.

The executed notebook remains the authoritative numerical evidence.

---

## 19. Engineering Conclusion

The PhysOps compute-cooling demonstrator illustrates how requirements-driven engineering, reduced-order physical modelling, uncertainty analysis, fault screening and multi-objective trade studies can support transparent architecture decisions.

Direct-to-chip liquid cooling remains the working preferred architecture, subject to final numerical reconciliation.

The study demonstrates a reproducible engineering decision-assurance methodology.

It does not constitute experimentally validated thermal performance, production qualification or operational reliability certification.

---

**Siddharth Kulkarni, PhD, MBA, CEng MIMechE**

PhysOps | Engineering Decision Assurance

Repository: https://github.com/drsidd10
