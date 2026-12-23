# Changelog

All notable changes to PhysOps are documented in this file.

The project follows the principles of *A potentially unsafe link has been removed* and uses *A potentially unsafe link has been removed* for tagged software releases.

## [Unreleased]

### Added

#### Engineering Decision Assurance

- Domain-neutral engineering decision concepts.
- Requirements definitions and compliance evaluation.
- Engineering objectives and constraints.
- Pareto dominance and architecture-ranking capabilities.
- Requirements-to-evidence traceability structures.
- Sensitivity and uncertainty result structures.

#### Battery Systems

- Battery architecture definitions.
- Reduced-order thermal assessment.
- Thermal operating-margin evaluation.
- Temperature-dependent ageing indicators.
- Safety-informed compliance screening.
- Cooling-system cost assessment.
- Three-architecture battery thermal-management trade study.

#### AI-Compute Cooling

- Compute architecture definitions.
- Reduced-order thermal assessment.
- Junction-temperature evaluation.
- Thermal-resistance assessment.
- Cooling-system cost considerations.
- Synthetic 120 kW rack cooling trade study.
- Elevated inlet-temperature scenarios.
- Degraded coolant-flow assessment.

#### Engineering Demonstrators

- `01_battery_trade_study.ipynb`
- `02_compute_cooling_trade_study.ipynb`
- `03_uncertainty_and_sensitivity.ipynb`

The notebooks demonstrate thermal assessment, requirements compliance, fault analysis, uncertainty, sensitivity and architecture decision methods.

Some notebook models are independently implemented rather than executed through shared package APIs.

#### Automated Verification

- Unit testing.
- Integration testing.
- Engineering-invariant verification.
- Public API acceptance testing.
- Coverage reporting.

The previously reported verification baseline comprises:

- 179 passing automated tests.
- 96% statement coverage.

These results apply to the tested repository revision and require regeneration following code changes.

#### Documentation

- Product vision.
- Engineering objectives.
- Requirements documentation.
- System architecture.
- Risk register.
- Development roadmap.
- Architecture decision records.
- Technical debt register.
- Battery engineering decision report.
- Compute-cooling engineering decision report.

### Changed

- Clarified the distinction between reusable package functionality and standalone notebook implementations.
- Documented the limits of synthetic engineering inputs.
- Distinguished software verification from physical-model validation.
- Clarified uncertainty-analysis capabilities and outstanding integration work.
- Refined the repository's publication scope around two engineering demonstrators.

### Deferred

- Dedicated CLI test coverage.
- Direct compute architecture compliance-aggregation tests.
- Experimental battery thermal and ageing validation.
- Independent compute thermal-hydraulic validation.
- Fully integrated reusable uncertainty-propagation engine.
- Notebook-to-package model reconciliation where implementations differ.

### Known Limitations

- Reduced-order engineering models use illustrative assumptions.
- Synthetic uncertainty distributions are not empirically calibrated.
- Automated tests do not establish physical-model accuracy.
- Engineering studies do not constitute production qualification.
- No functional safety certification is claimed.

---

## Release Policy

A tagged PhysOps release should be created only after:

1. Package installation succeeds.
2. Automated tests pass.
3. Published notebook results are reproducible.
4. Engineering reports match their authoritative calculations.
5. Known limitations are documented.
6. Package metadata and citation information are consistent.
7. Release documentation accurately describes implemented capabilities.

The `[Unreleased]` section should be moved to a versioned entry when the corresponding release is actually published.

No release date or completed publication is implied by this document.
