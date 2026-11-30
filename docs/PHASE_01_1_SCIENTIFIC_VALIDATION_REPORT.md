# Phase 01.1 scientific validation report

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## 1. Executive Summary

Phase 01.1 is INCOMPLETE. External novelty supports a narrowly scoped replication and extension. Confidential local analysis found substantive overlap in the detector line of AETHON. The current design cannot be certified as an independent publication.

## 2. Baseline Verification

Clean Windows workspace on develop at `b87d1ef7165d427a46fd90e0897b28a5f2916009`, matching origin/develop. Remote main at `848647c72e0b11b620a947775bbda8123182fb4e`. Repository PRIVATE. Existing CPython 3.12.13 used. The original phase report and audit remain immutable historical records.

## 3. Scientific Novelty Assessment

AC-05 passes for a bounded external-literature gap. Existing methods already cover low-FPR evaluation and latency–F1 fronts. Ranked discovery and citation chaining were targeted. [Assessment](validation/SCIENTIFIC_NOVELTY_ASSESSMENT.md)

## 4. Closest Related Works

Compared Akinrele and Gowda, BERM and PromptShield across 18 dimensions. Backward citation tracing verified archival PIGuard, and BERM confirmed later PromptShield benchmark use. Three verified references were added. [Comparison](validation/CLOSEST_RELATED_WORKS_COMPARISON.md) · [Search log](references/extended_search_log.csv)

## 5. Revised Scientific Contribution

Candidate: uncertainty-aware operational selection of standalone CPU detectors. Seek an independently designed operating-point study, or a transparent linked extension. The existing working title was retained. [Differentiation](validation/CONTRIBUTION_DIFFERENTIATION_MATRIX.md)

## 6. AETHON Independence Assessment

AC-26 FAIL for current design. The researcher supplied the file and approved local read-only review. The reader was installed in an isolated temporary directory; the PDF remained at origin. Public methods, shared claims and evidence structure were compared at chapter/section/page level. The repository includes a minimized methodological summary and omits the file, its path and unpublished numerical outcomes. [Comparison](validation/AETHON_PROMETHEUS_COMPARISON_MATRIX.md)

## 7. Research Questions and Hypotheses

Retain one confirmatory question and five exploratory questions. H1 tests paired recall difference against zero. Operational superiority also requires clearing a signed practical margin and verifying operating FPR for both candidates. [Hypotheses](HYPOTHESES.md)

## 8. Operational Constraints

Proposed primary settings: 1% FPR, 0.02 recall margin, CPU batch one. Interactive example: 10 ms warm P95, 256 MiB peak RSS, 50 MiB deployable assets. Stricter FPRs and resource tiers are conditional sensitivity settings. [Constraints](validation/OPERATIONAL_CONSTRAINTS_ANALYSIS.md)

## 9. Rare False Positive Analysis

Verified one-sided exact n floors at zero errors, with separate nonzero-count, precision and power analyses. All-zero cluster bootstraps can be degenerate. [Rare events](validation/RARE_EVENT_STATISTICAL_ANALYSIS.md)

## 10. Sample Size Requirements

At 95% confidence under independence, 0.1%, 0.5% and 1% need at least 2,995, 598 and 299 eligible negatives respectively when zero FP are observed. Public totals cannot certify suitable independent negative cohorts. [Planning](validation/SAMPLE_SIZE_AND_PRECISION_ANALYSIS.md)

## 11. Statistical Methodology

Nominal α=0.05, 95% confidence, proposed 10,000 draws, Holm for a prespecified confirmatory family if applicable and simultaneous directional bounds for operational decisions. Positive-pair adequacy requires clustered planning. [Analysis plan](STATISTICAL_ANALYSIS_PLAN.md)

## 12. Uncertainty-Aware Pareto Analysis

Conditional front and constraint stability supplement separate coverage-controlled feasibility labels. Prespecified bounds permit FEASIBLE, INFEASIBLE and INDETERMINATE decisions. [Pareto protocol](validation/UNCERTAINTY_AWARE_PARETO_PROTOCOL.md)

## 13. Journal and Voucher Verification

JAAI identity and eISSN 2972-4503 confirmed. OJS lists USD 500 APC. Individual voucher terms, publisher legal entity and selective indexing remain unresolved. No journal contact. [Verification](validation/JOURNAL_AND_VOUCHER_VERIFICATION.md)

## 14. Methodological Audit Remediation

One resolved, seven partially resolved and two open. A02 changed from blocked evidence acquisition to open redesign following local evidence. The other open issue is pretraining provenance. [Matrix](validation/METHODOLOGICAL_REMEDIATION_MATRIX.md)

## 15. Researcher Decision Register

Fourteen pending decisions, including independent redesign versus declared extension, title and statistical gates, data rights, venue and closure. [Decision register](validation/RESEARCHER_DECISION_REGISTER.md)

## 16. Regression and Security Tests

Existing environment: pytest (1 passed), Ruff, Bandit, pip check and pip-audit returned zero. No known dependency vulnerabilities were reported for auditable packages. The unpublished package was skipped by public registry identity lookup; Bandit scanned src. Staged Git hook and structural checks also ran. No datasets were downloaded or classifiers trained.

## 17. GitHub Actions Results

The validation protocols commit passed Windows CI, including credential scan, dependency checks, lint, tests and security checks. The exact final submission is identified by the final report path history and its corresponding develop push run. [Validation run](https://github.com/leobrusc/prometheus-pi-benchmark/actions/runs/46444762904) · [Develop CI](https://github.com/leobrusc/prometheus-pi-benchmark/actions/workflows/ci.yml?query=branch%3Adevelop)

## 18. Created and Modified Artifacts

17 files added and 12 baseline files modified. Changes include validation documents, extended evidence records and one proposed configuration. No source, dependency or workflow changes. The baseline-to-submission Git diff is the inventory.

## 19. Commit History

`e101a96` introduced external literature, methodological proposals and the initial evidence-gap record. The subsequent report commit records the completed local assessment and supersedes the initial AETHON disposition.

## 20. Updated Acceptance Criteria

| Criterion | Requirement | Status | Reassessment |
| --- | --- | --- | --- |
| AC-01 | Phase 00 baseline verified | PASS | Verified historical commits and private remote |
| AC-02 | Literature protocol documented | PASS | Existing protocol plus extended dated discovery |
| AC-03 | Search evidence recorded | PASS | Eight extended search entries, with coverage limitations |
| AC-04 | Bibliographic metadata verified | PASS | Fourteen source-verified metadata records |
| AC-05 | Research gap supported | PASS | Bounded external replication-and-extension gap supported |
| AC-06 | Contribution defined | PASS | Defined with scope limits; independent framing requires redesign |
| AC-07 | Questions documented | PASS | Six questions reassessed |
| AC-08 | Confirmatory and exploratory analyses differentiated | PASS | One H1 and five exploratory questions retained |
| AC-09 | Threat model documented | PASS | Offline detector boundary preserved |
| AC-10 | Taxonomy documented | PASS | Versioned taxonomy remains applicable |
| AC-11 | Dataset criteria defined | PASS | Dataset criteria plus eligibility check |
| AC-12 | Leakage protocol defined | PASS | Lineage grouping and held-out restrictions preserved |
| AC-13 | Model selection justified | PASS | Comparators and matched budget covered |
| AC-14 | Design documented | PASS | Prospective freeze and separated verification |
| AC-15 | Metrics defined | PASS | Metric and operational boundaries clarified |
| AC-16 | Profiling documented | PASS | CPU and session protocol retained and refined |
| AC-17 | Robustness documented | PASS | Static paired robustness design retained |
| AC-18 | Generalization documented | PASS | Lineage-aware generalization retained |
| AC-19 | Statistics documented | PASS | Exact and cluster-aware methods with positive adequacy |
| AC-20 | Multiobjective analysis documented | PASS | Joint decision and resampling procedures documented |
| AC-21 | Reproducibility defined | PASS | Phase 00 infrastructure preserved |
| AC-22 | Integrity policy defined | PASS | Local review and disclosure require independent evidence |
| AC-23 | Risks documented | PASS | Residual overlap and data risks updated |
| AC-24 | Traceability completed | PASS | Six questions with unchanged evaluation responsibility |
| AC-25 | Publication strategy documented | PASS | Corrected venue and verified policies; individual terms unresolved |
| AC-26 | AETHON independence assessed | FAIL | Current design has substantive overlap with AETHON detector claims |
| AC-27 | Master protocol consolidated | PASS | Master includes Phase 01.1 disposition |
| AC-28 | Methodological audit completed | PASS | All ten findings reassessed |
| AC-29 | Regression checks passed | PASS | Five baseline checks passed |
| AC-30 | Security audits executed | PASS | Bandit, dependency audit and credential scanning completed with exclusions stated |
| AC-31 | GitHub Actions passed | PASS | Validation-protocol workflow passed; exact final revision tracked in branch Actions |
| AC-32 | Development branch synchronized | PASS | Current validation-protocol commit matched origin/develop; final synchronization verified after publication |
| AC-33 | Phase report generated | PASS | This validation report |
| AC-34 | Researcher approval obtained | PENDING | Explicit approval pending |

32 PASS, 1 PENDING, 0 BLOCKED, 1 FAIL.

## 21. Outstanding Blockers

Separate the detector contribution and data lineage from AETHON or change the publication framing to a declared linked extension. Confirm source rights and adequacy, operational constraints, voucher terms and obtain explicit researcher approval.

## 22. Final Phase Status

INCOMPLETE. Submitted for human review with a failed scientific-independence gate in the current design. Phase 02 remains unopened.
