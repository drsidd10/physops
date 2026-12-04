# Contributing to PhysOps

Thank you for contributing to PhysOps.

PhysOps is an engineering-first repository focused on decision assurance for physical systems. Contributions should improve technical quality, reproducibility, traceability or engineering communication.

---

## Contribution Principles

Contributions should support one or more of the following objectives:

- Physical-system modelling
- Requirements traceability
- Verification methods
- Compliance assessment
- Engineering decision support
- Technical documentation

---

## Engineering Standards

All contributions should demonstrate:

### Correctness

Engineering calculations, analyses and examples should be technically defensible and appropriately referenced where required.

### Reproducibility

Results must be reproducible from repository contents.

### Traceability

Changes should be linked to requirements, assumptions or documented engineering rationale.

### Transparency

Assumptions, limitations and simplifications should be explicitly documented.

---

## Workflow

1. Create a feature branch.

```bash {preview="false"}
git checkout -b feature/my-change
```

2. Implement changes.

3. Run tests.

```bash {preview="false"}
pytest
```

4. Update documentation if required.

5. Submit a pull request.

---

## Pull Request Checklist

Before submitting a pull request, confirm:

- [ ] Code executes successfully
- [ ] Tests pass
- [ ] Documentation is updated
- [ ] Assumptions are documented
- [ ] No proprietary data is included
- [ ] Engineering rationale is provided where relevant

---

## Repository Scope

PhysOps focuses on:

- Battery systems
- Thermal management
- Compute cooling
- Requirements engineering
- Verification engineering
- Trade-off analysis
- Systems engineering
- Engineering decision assurance

The repository does not aim to replace commercial simulation tools, battery-design platforms or enterprise digital-twin environments.

---

## Reporting Issues

Issues should include:

### Problem Description

Clear description of observed behaviour.

### Expected Behaviour

Desired outcome.

### Reproduction Steps

Steps required to reproduce the issue.

### Environment

- Operating System
- Python Version
- Package Version

---

## Code of Conduct

Contributors are expected to maintain a constructive and professional environment focused on technical discussion and engineering best practice.

---

## Contribution Philosophy

Every contribution should improve one of the following:

```text
Requirements

 ↓

Engineering Analysis

 ↓

Verification

 ↓

Evidence

 ↓

Decision
```

This workflow represents the core philosophy of PhysOps.