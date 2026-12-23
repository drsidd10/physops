# PhysOps | Engineering Risk Register

**Document Type:** Engineering and Software Project Risk Register  
**Scope:** Battery Systems and AI-Compute Cooling  
**Project Phase:** Publication and Release Preparation  
**Author:** Siddharth Kulkarni, PhD, MBA, CEng MIMechE

---

## 1. Purpose

This register identifies and manages risks that could compromise the technical credibility, reproducibility, maintainability or publication quality of PhysOps.

PhysOps is an engineering decision-assurance platform demonstrating how physics-based modelling, requirements traceability, verification evidence, uncertainty and architecture trade studies can support transparent engineering decisions.

The principal project risk is not simply software failure.

It is the possibility that engineering recommendations are interpreted as more physically accurate, complete or validated than the supporting evidence justifies.

The risk register therefore distinguishes software implementation risks from physical-model and decision-assurance risks.

---

## 2. Risk Assessment Method

Risks are assessed using qualitative probability and impact ratings.

### Probability

| Rating | Definition |
|---|---|
| Low | Unlikely under the current project conditions |
| Medium | Credible possibility requiring monitoring |
| High | Likely without appropriate controls |

### Impact

| Rating | Definition |
|---|---|
| Low | Limited effect on project outcomes |
| Medium | Material effect on quality, reproducibility or delivery |
| High | Significant effect on engineering credibility, publication or decision integrity |

Ratings represent engineering judgement.

They are not derived from statistically calibrated failure probabilities.

---

## 3. Risk Register

| ID | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| RISK-001 | Excessive project scope | Medium | High | Freeze the current scope around battery and compute demonstrators |
| RISK-002 | Framework complexity exceeds engineering value | Medium | High | Prioritise reproducible engineering workflows over additional abstraction |
| RISK-003 | Battery demonstrator dominates platform architecture | Low | Medium | Maintain domain-neutral requirements and decision concepts |
| RISK-004 | Compute demonstrator diverges from reusable architecture | High | High | Document model differences and reconcile numerical implementations before equivalence claims |
| RISK-005 | Insufficient verification evidence | Medium | High | Maintain automated tests, numerical checks and explicit validation limitations |
| RISK-006 | Weak or inconsistent requirements definitions | Medium | High | Maintain authoritative requirement baselines within executable studies |
| RISK-007 | Documentation diverges from implementation | Medium | High | Reconcile reports, architecture documentation and README with executed evidence |
| RISK-008 | Tooling complexity delays publication | Medium | Medium | Retain minimal CI and avoid unnecessary infrastructure |
| RISK-009 | Repository becomes simulation-focused rather than decision-focused | Medium | High | Preserve requirements, uncertainty, trade-offs and decision evidence |
| RISK-010 | Loss of requirements-to-decision traceability | Medium | High | Maintain identifiable requirement IDs, compliance outputs and decision records |
| RISK-011 | Physical-model accuracy is overstated | High | High | Clearly distinguish software verification from experimental validation |
| RISK-012 | Synthetic data is mistaken for measured engineering evidence | Medium | High | Label synthetic inputs, assumptions and results explicitly |
| RISK-013 | Notebook results cannot be reproduced | Medium | High | Use controlled dependencies, fixed seeds and clean execution checks |
| RISK-014 | Engineering reports contain unsupported numerical claims | Medium | High | Reconcile every reported numerical result with authoritative notebook outputs |
| RISK-015 | Uncertainty results are interpreted as real-world reliability | Medium | High | Document assumed distributions, model limitations and conditional probabilities |

---

## 4. Highest-Priority Risks

### RISK-004: Compute Architecture Divergence

**Risk:** The flagship compute notebook and reusable compute package use different modelling formulations.

**Potential Consequence:** Users may incorrectly assume that results from the notebook validate the reusable package or that the two implementations produce equivalent predictions.

**Controls:**

- Document the implementation boundary.
- Identify authoritative numerical evidence.
- Avoid unsupported equivalence claims.
- Reconcile models before claiming interchangeable results.

**Current Status:** Open technical limitation.

---

### RISK-011: Physical-Model Validity

**Risk:** Passing software tests may be incorrectly interpreted as evidence of experimentally validated engineering models.

**Potential Consequence:** Unsupported confidence in predicted thermal performance, ageing exposure or architecture recommendations.

**Controls:**

- Explicitly identify reduced-order assumptions.
- Maintain independent numerical verification.
- Document physical-validation gaps.
- Avoid production qualification claims.
- Require independent benchmarks before validated-performance claims.

**Current Status:** Open technical limitation.

---

### RISK-013: Reproducibility

**Risk:** Published notebook results may differ across environments or fail because of dependency, execution-order or version issues.

**Potential Consequence:** Reduced confidence in the engineering evidence and difficulty reproducing published decisions.

**Controls:**

- Maintain declared dependencies.
- Use deterministic random seeds.
- Execute notebooks from a restarted kernel.
- Verify numerical assertions.
- Record the tested environment.
- Reconcile outputs following implementation changes.

**Current Status:** Requires final release verification.

---

### RISK-014: Numerical Reporting Integrity

**Risk:** Engineering reports may contain numerical values that do not match the final executable studies.

**Potential Consequence:** Incorrect architecture recommendations or unsupported performance claims.

**Controls:**

- Treat executed notebooks as authoritative.
- Compare report tables with calculated outputs.
- Verify units and operating scenarios.
- Confirm final decision records.
- Avoid introducing values not supported by the models.

**Current Status:** Compute report reconciliation outstanding.

---

### RISK-015: Uncertainty Interpretation

**Risk:** Monte Carlo compliance probabilities may be presented as real-world reliability estimates.

**Potential Consequence:** Misleading claims about engineering robustness or safety.

**Controls:**

- Declare input distributions.
- Identify synthetic assumptions.
- Distinguish sampling uncertainty from model uncertainty.
- Avoid interpreting compliance fractions as field reliability.
- Document the limits of the reduced-order models.

**Current Status:** Managed through documentation; physical uncertainty calibration remains outstanding.

---

## 5. Scope and Delivery Risks

### Scope Creep

Unnecessary expansion remains a significant threat to completing the current publication objective.

The project scope is therefore restricted to:

- Battery thermal-management assessment
- AI-compute cooling assessment
- Requirements and decision assurance
- Verification evidence
- Uncertainty and sensitivity
- Architecture trade studies

Additional engineering domains, AI models, real-time digital twins and separate demonstration frameworks are excluded from the current release.

### Tooling Complexity

Repository infrastructure should remain proportionate to the engineering value delivered.

A minimal automated testing workflow is sufficient for the current publication objective.

Additional CI, deployment or release infrastructure should be introduced only when justified.

---

## 6. Engineering Model Risks

### Battery Systems

Principal risks include:

- Simplified thermal behaviour
- Uncalibrated ageing relationships
- Limited spatial temperature representation
- Synthetic cooling-fault assumptions
- Unverified cost and mass assumptions

### Compute Cooling

Principal risks include:

- Simplified thermal-resistance networks
- Limited hydraulic coupling
- Unvalidated pressure-drop assumptions
- Uncalibrated cooling-fault severity
- Incomplete coolant-flow distribution modelling
- Notebook-to-package model differences

These limitations affect the interpretation of physical predictions.

They do not invalidate the use of the demonstrators to illustrate engineering decision-assurance methods.

---

## 7. Requirements and Traceability Risks

Requirements-related risks include:

- Ambiguous acceptance criteria
- Inconsistent units
- Missing model outputs
- Incorrect compliance margins
- Incomplete verification evidence
- Untraceable architecture recommendations

Controls include:

1. Unique requirement identifiers.
2. Explicit comparison operators.
3. Documented acceptance thresholds.
4. Consistent engineering units.
5. Reproducible compliance calculations.
6. Traceable decision records.

Missing evidence must not be treated as compliance.

---

## 8. Publication Risks

The principal publication risks are:

| Risk Area | Required Control |
|---|---|
| Unsupported engineering claims | Verify against executable evidence |
| Incorrect numerical results | Reconcile reports with notebooks |
| Missing dependencies | Verify installation |
| Broken notebook execution | Restart and run all cells |
| Misleading coverage claims | Regenerate test evidence |
| Synthetic data ambiguity | Label data provenance |
| Missing model limitations | Maintain technical debt documentation |
| Broken repository links | Complete publication audit |
| Confidential information | Use only authorised public or synthetic material |

These controls support responsible publication.

---

## 9. Risk Ownership and Review

The project maintainer is responsible for maintaining this register and reviewing material risks before publication.

Risks should be reassessed when:

- Engineering models change.
- Requirements are modified.
- New evidence becomes available.
- Notebook results change.
- Architecture recommendations are revised.
- A release is prepared.

A risk may be reduced through additional verification or validation evidence.

It should not be closed solely because the corresponding software executes successfully.

---

## 10. Relationship to Technical Debt

The risk register and technical debt register serve different purposes.

**Risk Register**

Identifies potential consequences affecting engineering credibility, quality and delivery.

**Technical Debt Register**

Records known implementation gaps, validation limitations and deferred improvements.

Related documents:

- `docs/TECHNICAL_DEBT.md`
- `docs/REQUIREMENTS.md`
- `docs/SYSTEM_ARCHITECTURE.md`
- `docs/ROADMAP.md`

The registers should remain consistent without duplicating detailed implementation plans.

---

## 11. Current Risk Position

PhysOps has established a substantial software-testing foundation.

The previously reported verification baseline comprises:

- 179 passing automated tests
- 96% statement coverage

These results support confidence in the software behaviours exercised by the tests.

They do not establish physical-model validity.

The most important remaining risks concern:

1. Physical-model credibility.
2. Compute notebook-to-package consistency.
3. Reproducibility of published evidence.
4. Numerical consistency between reports and notebooks.
5. Appropriate interpretation of uncertainty.

These risks are manageable through transparent documentation and disciplined publication checks.

---

## 12. Risk Acceptance Principles

PhysOps may be published as a synthetic engineering decision-assurance demonstrator while physical-model validation remains incomplete.

However:

- Unsupported physical-performance claims must not be made.
- Synthetic data must not be represented as measured evidence.
- Software test coverage must not be presented as experimental validation.
- Safety-informed screening must not be represented as certification.
- Architecture recommendations must remain conditional on their declared assumptions.
- Known limitations must remain accessible to repository users.

The acceptance of documented technical limitations does not imply acceptance of misleading engineering claims.

---

## 13. Engineering Principle

Engineering risk management is not the elimination of every uncertainty.

It is the disciplined identification, assessment and communication of uncertainties that could materially influence engineering decisions.

**PhysOps prioritises transparent engineering evidence, reproducible calculations and defensible decision-making over unsupported claims of completeness or physical accuracy.**
