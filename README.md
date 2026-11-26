# PROMETHEUS

A reproducible multi-objective benchmark for evaluating the predictive performance, computational efficiency, and generalization of lightweight machine learning models for prompt injection detection in large language models.

## Research objectives

Compare detection quality on held-out data, measure latency and resource use under controlled conditions, and assess transfer across data sources. Record trade-offs among these objectives so readers can judge suitability for their own deployment constraints.

## Repository structure

- `src/prometheus_pi/` contains the Python package.
- `tests/` contains unit and integration tests.
- `configs/`, `experiments/`, `notebooks/`, and `scripts/` support repeatable runs.
- `data/` holds local datasets and `results/` holds metrics, figures, tables, and models.
- `docs/` and `paper/` contain project documentation and manuscript material.

## Installation

Use CPython 3.12. The pinned development environment targets 64-bit Windows, matching CI. On Windows PowerShell, run the following from the repository root after selecting a Python 3.12 interpreter registered with the launcher.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\python.exe -m pip check
git config --local core.hooksPath .githooks
```

For uv-managed Python, use the executable path listed by `py -0p` to create the environment if the launcher cannot resolve it by version.

## Development workflow

Use short-lived branches from `develop`. Run `python -m ruff check .`, `python -m pytest -v`, `python -m bandit -r src`, and `python -m pip_audit` with the virtual environment interpreter. Follow CONTRIBUTING.md for lock generation.

## Reproducibility

Record the commit, Python version, operating system, hardware, configuration, random seeds, and input provenance for each run. Store split definitions independently of model fitting. Compare resource measurements under consistent workload and hardware conditions.

## Security

Keep credentials in approved local or CI secret stores. Treat datasets and notebook inputs as untrusted content. Keep datasets and serialized models out of Git. See SECURITY.md for reporting and local secret scanning.

## Citation

Cite Leonardo Bruscagini de Lima (Universidade Estadual de Campinas), *PROMETHEUS*, version 0.1.0. Use the repository’s CITATION.cff for machine-readable metadata and record the commit used in your study.

## Project status

Phase 00 establishes research infrastructure. Dataset selection, evaluation protocol, and model experiments are outside this phase.
