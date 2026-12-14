# Fault-Aware Verification for Agentic Molecular Docking

**Status: early-stage research prototype (December 2026); biological validation not performed.**

This independent research project investigates whether deterministic checks and, in future, an evidence-grounded agent can help researchers detect errors in molecular docking workflows. The long-term study proposes comparing (1) conventional workflows, (2) unverified AI-agent workflows, and (3) verification-enhanced agents.

## What works today

- Deterministic Python validation of **synthetic** docking configuration fields.
- Injection of five controlled configuration faults.
- A small labeled smoke-test script and automated unit tests.

**This prototype does not perform docking, analyze real molecules, use Vecura or an LLM, or provide scientific findings.** Metrics from the synthetic smoke test are not evidence of improved docking accuracy.

## Run locally

Python 3.10+; no dependencies:

```bash
python app.py
python -m unittest discover -s tests -v
```

## Research documentation

- [Methodology and planned comparisons](docs/methodology.md)
- [Proposed biological validation](docs/biological_validation_plan.md)

## Roadmap

1. Integrate real docking engine and controlled protein–ligand benchmarks.
2. Build agent / non-agent baselines with versioned environments.
3. Add evidence-grounded retrieval, deterministic verification and bounded recovery.
4. Evaluate fault detection, false rejection, reproducibility, workflow completion and overhead.
5. Compare predicted ligand poses against experimentally determined references.

**Researcher:** Raju N. Seelam, independent researcher. This repository does not imply endorsement by any named university or platform. All mentioned future tools are proposed, not implemented.
