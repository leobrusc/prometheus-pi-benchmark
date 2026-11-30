# Multiplatform engineering validation

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

| Check | Canonical Windows | Ubuntu WSL2 |
| --- | --- | --- |
| pytest | 21 passed using CPython 3.12.13 | 21 passed using CPython 3.12.13, including actual pipe-based integration |
| Ruff | All checks passed | All checks passed |
| Bandit | Passed on src, including the new probe | Passed on src |
| Dependency consistency | IQ-01 checkpoint pip check passed; IQ-02 changes add no dependencies | uv pip check and pip check passed |
| pip-audit | IQ-01 checkpoint returned no known vulnerabilities for auditable packages | No known vulnerabilities for auditable packages |

The original 15 tests were retained and six parser/accounting tests added. The package's existing integration test exercises an actual local service child. Unit tests alone provide no kernel quota evidence; active kernel controls are recorded separately. pip-audit in both environments excluded unpublished prometheus-pi 0.1.0 from public registry lookup. Bandit scanned the local source; this does not establish absence of all vulnerabilities. An initial Windows lint check detected one import-format issue, corrected before commit and rerun. No new Bandit suppressions were introduced. [CPU verification](CGROUPS_V2_ACTIVE_CPU_VALIDATION.md)
