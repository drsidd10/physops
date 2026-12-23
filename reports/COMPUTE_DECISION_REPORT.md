# PhysOps | 120 kW AI-Compute Cooling Architecture Decision Report

**Study ID:** PHY-CMP-120KW-001  
**Decision ID:** DEC-CMP-001  
**Classification:** Public synthetic engineering demonstrator  
**Status:** Model implementation available; numerical report reconciliation required  
**Author:** Siddharth Kulkarni, PhD, MBA, CEng MIMechE

---

## 1. Executive Summary

This study investigates cooling architecture selection for a synthetic 120 kW AI-compute rack.

The objective is to demonstrate how thermal-hydraulic modelling, requirements compliance, fault analysis, uncertainty quantification, sensitivity analysis and multi-objective optimisation can support defensible engineering architecture decisions.

Three cooling architectures are evaluated:

1. Enhanced air cooling
2. Direct-to-chip liquid cooling
3. Single-phase immersion cooling

The study considers 35°C and 45°C inlet-temperature conditions and a 20% coolant-flow imbalance scenario.

The architecture assessment examines thermal performance, cooling-system resource requirements, implementation cost and resilience under degraded operation.

**Working architecture preference: Direct-to-chip liquid cooling.**

This preference reflects the study's intended balance between thermal performance, cooling-system energy and implementation cost.

It must not be presented as the final numerically verified selection until the executed decision record from the flagship compute notebook has been reconciled with this report.

---

## 2. Engineering Problem

High-density AI-compute infrastructure introduces significant thermal-management challenges.

Increasing compute power density creates competing requirements involving:

- Semiconductor junction temperature
- Cooling-system thermal resistance
- Coolant inlet temperature
- Coolant flow distribution
- Hydraulic pressure losses
- Pumping and auxiliary energy
- Cooling-system cost
- Fault tolerance
- Infrastructure integration
- Operational reliability

A cooling architecture must be evaluated against the complete set of engineering constraints.

The lowest-temperature solution is not necessarily the lowest-cost or most energy-efficient architecture.

PhysOps evaluates these competing objectives through a requirements-driven decision workflow.

---

## 3. Study Scope

### Included

- Synthetic 120 kW rack operating point
- Enhanced air cooling
- Direct-to-chip liquid cooling
- Single-phase immersion cooling
- 35°C and 45°C inlet-temperature cases
- Reduced-order thermal assessment
- Cooling-system energy and hydraulic assumptions
- 20% flow-imbalance fault
- Junction-temperature screening
- Requirements compliance
- Monte Carlo uncertainty
- Sensitivity analysis
- Cost and thermal Pareto screening
- Traceable architecture decision record

### Excluded

- Detailed server mechanical design
- Full CFD
- Detailed manifold network optimisation
- Experimental cold-plate characterisation
- Production CDU design
- Facility-wide thermal modelling
- Supplier qualification
- Full facility PUE assessment
- Water-use effectiveness
- Production reliability certification

The study is intended for early-stage architecture comparison.

---

## 4. Architecture Alternatives

| Architecture | Principal Advantage | Principal Limitation |
|---|---|---|
| Enhanced Air | Familiar infrastructure and lower integration complexity | Increasing thermal limitations at high rack power density |
| Direct-to-Chip Liquid | Targeted heat removal and potentially lower cooling auxiliary energy | Hydraulic integration, cold-plate design and coolant management |
| Single-Phase Immersion | Strong thermal coupling and high-density cooling potential | Higher integration complexity and maintenance considerations |

These characteristics describe the architectural trade-offs being investigated.

Their relative importance depends on the declared requirements and synthetic model assumptions.

---

## 5. Operating Scenarios

The flagship study evaluates the following engineering conditions.

| Scenario | Operating Condition | Engineering Objective |
|---|---|---|
| Nominal | Baseline cooling operation | Establish architecture performance |
| Warm Water | 35°C inlet condition | Evaluate elevated inlet-temperature operation |
| High Inlet Temperature | 45°C inlet condition | Evaluate thermal-margin reduction |
| Flow Imbalance | 20% coolant-flow imbalance | Assess degraded hydraulic distribution |
| Uncertainty | Sampled operating and model parameters | Evaluate decision robustness |

The 20% flow-imbalance case is a screening fault assumption.

It is not a demonstrated failure rate or validated worst-case fault.

---

## 6. Thermal Assessment Methodology

The compute notebook implements reduced-order thermal relationships for architecture screening.

The engineering assessment considers:

- Heat generation
- Thermal resistance
- Coolant inlet temperature
- Junction-temperature prediction
- Thermal operating margin
- Cooling-system performance

A representative reduced-order relationship is:

**Tjunction = Tinlet + Q × Reffective**

Where:

- Tjunction = predicted semiconductor junction temperature
- Tinlet = relevant cooling boundary temperature
- Q = thermal load associated with the assessed resistance network
- Reffective = effective thermal resistance

The exact implementation and definitions of the thermal network are governed by the executable compute notebook.

This report does not assume that the simplified reference model in notebook 03 is numerically interchangeable with the flagship compute model.

### Engineering Interpretation

Increasing inlet temperature reduces the available thermal margin.

Increasing effective thermal resistance increases predicted junction temperature.

Reduced coolant-flow effectiveness can increase thermal resistance and therefore junction temperature.

These relationships provide important model-verification expectations.

---

## 7. Thermal Performance and Compliance

The principal thermal assessment evaluates the ability of each architecture to satisfy the declared junction-temperature requirement.

The analysis must distinguish:

1. Nominal predicted temperature.
2. High-inlet-temperature predicted temperature.
3. Faulted predicted temperature.
4. Remaining thermal margin.
5. Uncertainty-adjusted temperature.

### Required Evidence

| Evidence | Authoritative Source |
|---|---|
| Nominal junction temperature | Compute notebook scenario results |
| 35°C inlet result | Compute notebook scenario results |
| 45°C inlet result | Compute notebook scenario results |
| Thermal margin | Requirements compliance output |
| Faulted junction temperature | Flow-imbalance assessment |
| P95 junction temperature | Monte Carlo results |

**Numerical reconciliation status:** The available notebook copy contains calculation code but no saved execution outputs. Accordingly, numerical values are intentionally not reproduced here without an executed result record.

This prevents the publication of unsupported temperatures or compliance margins.

---

## 8. Hydraulic and Cooling-System Assessment

Direct liquid cooling introduces hydraulic design considerations beyond thermal resistance alone.

Relevant engineering quantities include:

- Coolant mass flow
- Volumetric flow
- Pressure drop
- Pumping power
- Cold-plate resistance
- Flow distribution
- Coolant temperature rise

The underlying physical relationships include:

**Q = ṁ × cp × ΔT**

and

**Phydraulic = Δp × V̇**

Where:

- Q = transferred heat
- ṁ = coolant mass-flow rate
- cp = specific heat capacity
- ΔT = coolant temperature rise
- Δp = pressure difference
- V̇ = volumetric flow rate

Pump electrical power additionally depends on pump efficiency.

These relationships provide useful independent checks of thermal-hydraulic consistency.

However, their inclusion in this report does not imply that the current reusable PhysOps compute package fully implements coupled hydraulic calculations.

### Outstanding Verification

- Coolant energy-balance consistency
- Flow-rate unit conversion
- Pressure-drop assumptions
- Pump efficiency
- Hydraulic power
- Cold-plate performance
- Flow-maldistribution sensitivity

The hydraulic assumptions require independent verification before physical-performance claims can be made.

---

## 9. Flow-Imbalance Fault Assessment

The study includes a 20% coolant-flow imbalance scenario.

The purpose is to evaluate whether architecture selection changes when cooling distribution deteriorates.

The analysis should establish:

1. Predicted junction-temperature increase.
2. Remaining thermal margin.
3. Requirements compliance under degraded operation.
4. Architecture ranking under the fault condition.
5. Sensitivity to the assumed flow-loss mechanism.

### Engineering Interpretation

An architecture may satisfy nominal thermal requirements while becoming non-compliant during degraded operation.

Consequently, nominal temperature alone is insufficient for a defensible architecture recommendation.

Fault-response evidence should be considered alongside nominal performance.

The model does not establish fault-detection capability, system availability or operational reliability.

---

## 10. Cost and Auxiliary-Energy Trade-Offs

Cooling architecture selection involves both implementation expenditure and operating-energy implications.

### Cost Considerations

- Cooling hardware
- Cold plates or immersion equipment
- Coolant distribution infrastructure
- Pumps and heat exchangers
- Integration complexity
- Maintenance assumptions

### Energy Considerations

- Pumping power
- Fan power
- Heat-rejection requirements
- Auxiliary electrical consumption
- Continuous operating duty

For a constant auxiliary load:

**Annual auxiliary energy (MWh) = Auxiliary power (kW) × 8.76**

This assumes 8,760 operating hours annually.

### Decision Implication

Direct-to-chip liquid cooling may provide a favourable balance between thermal performance and auxiliary-energy consumption.

Immersion may offer additional thermal margin but with different cost and integration assumptions.

Enhanced air cooling provides a useful comparison baseline but may become constrained by the thermal requirements of high-density compute systems.

The final ranking must follow the executed cost and energy calculations rather than these qualitative expectations.

---

## 11. Monte Carlo Uncertainty Assessment

The compute notebook includes Monte Carlo analysis to investigate the influence of uncertain operating and model parameters.

The analysis considers uncertainty in the engineering inputs and evaluates the resulting distribution of thermal performance.

### Required Outputs

- P05 junction temperature
- P50 junction temperature
- P95 junction temperature
- Probability of satisfying the thermal requirement
- Thermal-margin distribution
- Architecture ranking under uncertainty

### Interpretation

A design with an acceptable nominal junction temperature may have insufficient margin at the upper end of its predicted temperature distribution.

The P95 result provides an additional screening measure.

However, P95 is conditional on the assumed input distributions and model structure.

It is not an experimentally established operating guarantee.

### Cross-Domain Reference

`notebooks/03_uncertainty_and_sensitivity.ipynb`

The third notebook independently demonstrates uncertainty propagation and decision screening.

Its synthetic surrogate results must not be substituted for the flagship compute notebook's numerical outputs.

---

## 12. Sensitivity Analysis

Sensitivity analysis identifies the engineering parameters most influential in the architecture assessment.

Relevant parameters include:

- Inlet temperature
- Thermal resistance
- Thermal load
- Coolant flow
- Hydraulic losses
- Auxiliary power
- Cost assumptions

### Engineering Value

Sensitivity results help identify:

1. Parameters requiring improved measurement.
2. Assumptions that dominate predicted performance.
3. Architecture vulnerabilities.
4. Areas where model fidelity should be improved.
5. Parameters that materially influence the final recommendation.

The ranking of sensitivity drivers must be taken from the executed study.

No empirical parameter importance is claimed without supporting results.

---

## 13. Requirements Compliance

The compute study follows a requirements-driven workflow.

### Principal Requirement Categories

| Category | Engineering Objective | Evidence |
|---|---|---|
| Thermal | Junction-temperature limit | Thermal assessment |
| Operating Conditions | 35°C and 45°C cases | Scenario comparison |
| Hydraulic | Cooling-system performance | Flow and pressure assumptions |
| Fault Tolerance | 20% flow imbalance | Fault assessment |
| Energy | Auxiliary-energy performance | Power calculations |
| Cost | Implementation and operating trade-offs | Cost model |
| Uncertainty | Robustness under parameter variation | Monte Carlo analysis |
| Decision | Traceable architecture selection | Decision record |

The exact requirement identifiers, limits and operators must remain those defined in the flagship notebook's `REQUIREMENTS` table.

This report does not create additional acceptance criteria.

---

## 14. Pareto and Multi-Objective Decision Analysis

The flagship study considers architecture performance across competing objectives.

Relevant objectives include:

- Thermal margin
- Junction-temperature risk
- Auxiliary-energy consumption
- Implementation cost
- Fault resilience

### Decision Process

**Step 1: Requirements Screening**

Reject architectures that fail the declared hard constraints.

**Step 2: Pareto Analysis**

Identify feasible alternatives that are not dominated across the selected objectives.

**Step 3: Weighted Decision Assessment**

Rank feasible alternatives using the disclosed objective weights.

**Step 4: Fault and Uncertainty Review**

Assess whether the recommendation remains defensible under degraded and uncertain conditions.

**Step 5: Decision Record**

Document the selected architecture, assumptions, evidence and limitations.

This process makes the recommendation reproducible and open to challenge.

---

## 15. Architecture Recommendation

### Working Preference: Direct-to-Chip Liquid Cooling

Direct-to-chip liquid cooling is the leading architecture hypothesis because it offers a potentially favourable balance of:

- Thermal performance
- High-density cooling capability
- Auxiliary-energy consumption
- System integration
- Implementation cost

### Enhanced Air

Retained as the lower-complexity architecture comparator.

Its suitability must be established against the 120 kW thermal requirements.

### Single-Phase Immersion

Retained as the alternative offering potentially stronger thermal performance, subject to cost, maintenance and integration assumptions.

### Decision Qualification

The final selected architecture must be obtained from the executed `DEC-CMP-001` decision record.

The notebook's actual feasibility screening, Pareto results and weighted ranking take precedence over the working preference stated here.

**Current report status: Decision pending numerical reconciliation.**

---

## 16. Engineering Verification

The following checks are necessary to support the compute architecture study:

| Verification Activity | Expected Evidence |
|---|---|
| Thermal calculation consistency | Numerical or analytical reference |
| Energy conservation | Heat-balance residual |
| Thermal resistance | Units and physical consistency |
| Flow conversion | Mass/volume-flow consistency |
| Hydraulic power | Pressure-flow-power relationship |
| Temperature monotonicity | Increased inlet temperature does not improve junction temperature |
| Fault directionality | Degraded cooling does not artificially improve thermal performance |
| Requirements evaluation | Correct pass/fail classification |
| Monte Carlo reproducibility | Fixed-seed repeatability |
| Pareto implementation | Correct dominance classification |

These checks establish software and model consistency only where implemented and passed.

They do not replace experimental validation.

---

## 17. Technical Limitations

The principal limitations are:

1. Synthetic architecture parameters.
2. Reduced-order thermal modelling.
3. Unvalidated cold-plate performance assumptions.
4. Simplified hydraulic behaviour.
5. Limited flow-distribution representation.
6. Uncalibrated fault severity.
7. Synthetic cost assumptions.
8. Uncalibrated uncertainty distributions.
9. No experimental junction-temperature correlation.
10. No production hardware qualification.

The reusable PhysOps compute package and the flagship notebook also require model-consistency review before their numerical results can be treated as interchangeable.

---

## 18. Model Validation and Maturation

Future validation should prioritise:

1. Supplier cold-plate thermal-resistance data.
2. Independent coolant energy-balance benchmarks.
3. Pressure-drop and pump-performance data.
4. Coolant property variation with temperature.
5. Flow-distribution verification.
6. Independent junction-temperature reference cases.
7. Transient cooling-fault response.
8. Uncertainty-distribution calibration.
9. Cost-model validation.
10. Notebook-to-package consistency.

These are future validation activities, not prerequisites for publishing a clearly labelled synthetic methods demonstrator.

---

## 19. Reproducibility and Evidence Sources

### Primary Executable Evidence

`notebooks/02_compute_cooling_trade_study.ipynb`

### Cross-Domain Uncertainty Demonstrator

`notebooks/03_uncertainty_and_sensitivity.ipynb`

### Technical Debt

`docs/TECHNICAL_DEBT.md`

### Reproduction Procedure

1. Install the repository's documented dependencies.
2. Open the flagship compute notebook.
3. Restart the Python kernel.
4. Execute all cells.
5. Confirm that verification checks pass.
6. Review the requirements compliance table.
7. Inspect nominal and faulted thermal results.
8. Review Monte Carlo and sensitivity outputs.
9. Confirm Pareto screening and weighted ranking.
10. Compare the final `DEC-CMP-001` decision record with this report.

The executed notebook is the authoritative numerical evidence source.

---

## 20. Final Engineering Conclusion

The PhysOps compute-cooling study demonstrates a structured approach to architecture decision assurance for high-density AI infrastructure.

It combines thermal-hydraulic considerations, operating scenarios, fault assessment, requirements compliance, uncertainty analysis and multi-objective trade-offs.

Direct-to-chip liquid cooling is the working preferred architecture, but the final selection must be confirmed against the executed flagship notebook.

The study provides a transparent, reproducible architecture-screening methodology.

It does not establish experimentally validated thermal performance, production reliability or a qualified cooling-system design.

---

**Author:** Siddharth Kulkarni, PhD, MBA, CEng MIMechE  
**Project:** PhysOps  
**Repository:** https://github.com/drsidd10