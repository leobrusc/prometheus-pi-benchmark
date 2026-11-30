# Phase 01.4 closure report

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## 1. Verdict

**INCOMPLETE.** A local reference service, timestamp-ledger instrumentation and short paired synthetic trials were implemented and verified. Several infrastructure controls worked, while independent SQC lineage, exact two-core equivalence and final scientific approval remain unestablished.

## 2. Baseline, approvals and scope

The repository started clean on private develop at `6a10f2e1daa18dd63abc6c9c2d07a1a79ded8996` with main at `848647c72e0b11b620a947775bbda8123182fb4e`. CPython 3.12.13 and the existing virtual environment were preserved. The mandatory Phase 01.3 documents and criteria were reviewed. The researcher authorized the synthetic service, code versioning and local tests with child-only controls. The researcher elected to await dataset definition and an authorized AETHON manifest. No datasets, confidential fingerprints or thesis contents were acquired for this phase. No approval of scientific claims, candidate parameters or Phase 02 was recorded. [Decision register](validation/RESEARCHER_DECISION_REGISTER.md)

## 3. Scientific independence and corpus admission

The AETHON architecture and historical detector findings remain reserved. The proposed PROMETHEUS contribution is the Security-Constrained Operational Feasibility Envelope, an empirical extension. The synthetic instrument is independent infrastructure evidence. It cannot establish the independence of the primary SQC or of the final experimental claims. AC-26 remains FAIL. There were no acquisition or private matching results. Generated fixtures qualify for OWC instrumentation only. No source is eligible for a primary SQC. [Boundary](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) · [Admission](validation/DATASET_ADMISSION_MATRIX.md) · [Audit](validation/DATASET_LINEAGE_AUDIT_REPORT.md)

## 4. Reference service and instrumentation

The standard-library child service uses local pipes, deterministic processing, bounded queues, verified worker identity and monotonic timestamps. It has no listening socket. All 3,600 intended arrivals in eight corrected sessions reconciled. The 180/s paired trials gave 893/1,080 timely stationary decisions and 369/1,080 timely bursty decisions. Both exceeded the candidate 5% miss ceiling at a 10 ms deadline. Low-cost controls and separate transport timestamps showed residual pipe/receive overhead under load. The observed outcomes apply to the synthetic instrument. No real detector, steady-state capacity or Phase 02 experiment was run. [Service](validation/REFERENCE_SERVICE_SPECIFICATION.md) · [Instrumentation](validation/END_TO_END_INSTRUMENTATION_REPORT.md) · [Session results](validation/REFERENCE_WORKLOAD_QUALIFICATION.md)

## 5. CPU and memory

Job hard-cap readback was 14.29% cycle share. Corrected controls dropped from 3.621–3.801 to 2.168–2.219 aggregate CPU-seconds per second. Worker affinity mapped to two distinct physical cores. Exact equivalence to two CPU cores remains unqualified. Windows rejected the attempted additional 520 MiB allocation under a 512 MiB job commit cap. Peak commit counters exceeded the cap after the failed charge. Per-process working set was measured separately, with no unique process-tree peak RSS guarantee. [Isolation](validation/RESOURCE_ISOLATION_VALIDATION.md)

## 6. Statistical feasibility, budget and pending decisions

The 299-negative exact floor for a single one-sided 95% bound at 1% FPR under zero false positives remains valid under independence. Real-target positive groups, operational session precision, rate-grid support and a frozen multiplicity policy remain necessary. The 2 pp recall retention margin and candidate deadlines and confidence levels are proposals. Corrected paired synthetic measurements used 15.449 wall seconds and 5.766 service CPU-seconds. Conservative planning estimates remain 4.32, 23.04 and 72 wall hours for 72, 384 and 1,200 sessions. CPU-core-hour allocations are separate reserve estimates. [Statistical update](validation/STATISTICAL_FEASIBILITY_QUALIFICATION.md) · [Budget](validation/COMPUTATIONAL_BUDGET_ESTIMATION.md)

## 7. Engineering validation and versioning

Local pytest passed 15 tests, including real child-process integration and deterministic admission, expiration, queue rejection and failure accounting. Ruff, default Bandit, pip check and pip-audit passed. A supplementary Bandit scan ignoring annotations returned four reviewed low-severity findings: the fixed interpreter invocation/import (B404 and B603) and two deterministic non-cryptographic simulation seeds (B311). These narrowly documented exclusions do not waive any verified vulnerability. pip-audit found no known vulnerabilities in auditable dependencies and skipped the unpublished local package. Bandit covered the package source. Git's staged credential check remains enabled. The delta adds twelve files and modifies four, including three profiling modules and two test modules. Core commit `cd93031` records implementation and evidence. This report's path history identifies the exact final handoff commit and its develop CI run. [Develop CI](https://github.com/leobrusc/prometheus-pi-benchmark/actions/workflows/ci.yml?query=branch%3Adevelop)

## 8. Acceptance ledger

Historical AC design requirements are distinguished from operational OR evidence gates.

| ID | Requirement | Evidence | Verification procedure | Status | Remaining dependency |
| --- | --- | --- | --- | --- | --- |
| AC-01 | Phase 00 baseline verified | [Phase 01.3 report](PHASE_01_3_QUALIFICATION_REPORT.md) | Compare baseline SHA, both remote refs, visibility and Python | PASS | None |
| AC-02 | Literature protocol documented | [Evidence](LITERATURE_REVIEW_PROTOCOL.md) | Inspect search/screening rules and coverage limits | PASS | None |
| AC-03 | Search evidence recorded | [Evidence](validation/OPERATIONAL_RELIABILITY_NOVELTY_ASSESSMENT.md) | Check dated queries and publisher-linked evidence | PASS | Ranked coverage remains bounded |
| AC-04 | Bibliographic metadata verified | [Evidence](references/literature_matrix.csv) | Cross-check metadata and linked bibliographic entries | PASS | No new literature priority claim |
| AC-05 | Research gap supported | [Evidence](validation/OPERATIONAL_RELIABILITY_NOVELTY_ASSESSMENT.md) | Compare established CPU-serving scope to proposed envelope | PASS | External novelty only |
| AC-06 | Contribution defined | [Evidence](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Review ownership, estimand, publication scope and underlying evidence | PASS | Explicit agreement pending |
| AC-07 | Questions documented | [Evidence](validation/WORKLOAD_DESIGN_SPECIFICATION.md) | Map operational questions to endpoints and corpus roles | PASS | Freeze proposed questions |
| AC-08 | Confirmatory and exploratory analyses differentiated | [Evidence](validation/OPERATIONAL_ESTIMAND_SPECIFICATION.md) | Identify directional hypothesis and supporting analysis | PASS | Approval before evaluation |
| AC-09 | Threat model documented | [Evidence](THREAT_MODEL.md) | Inspect classifier and application boundaries | PASS | None for current offline scope |
| AC-10 | Taxonomy documented | [Evidence](ATTACK_TAXONOMY.md) | Inspect taxonomy and static benchmark boundaries | PASS | None for current scope |
| AC-11 | Dataset criteria defined | [Evidence](validation/DATASET_ADMISSION_MATRIX.md) | Review eligibility against intended SQC/OWC role | PASS | No primary SQC admitted |
| AC-12 | Leakage protocol defined | [Evidence](validation/DATASET_LINEAGE_AUDIT_REPORT.md) | Review raw/normalized hashes, near matching and group exclusions as planned | PASS | Audit execution unauthorized pending manifest |
| AC-13 | Model selection justified | [Evidence](validation/DATASET_LINEAGE_QUALIFICATION.md) | Check controlled-classical and opaque checkpoint rationale | PASS | No detector fitted |
| AC-14 | Design documented | [Evidence](validation/REFERENCE_WORKLOAD_QUALIFICATION.md) | Verify cohort pairing, isolation, counts and timeout handling | PASS | Only synthetic qualification |
| AC-15 | Metrics defined | [Evidence](validation/END_TO_END_INSTRUMENTATION_REPORT.md) | Verify timing semantics and intended-arrival denominator | PASS | SLO values proposed |
| AC-16 | Profiling documented | [Evidence](validation/RESOURCE_ISOLATION_VALIDATION.md) | Check corrected worker PID, clock and job readback | PASS | Reference equivalence remains open under OR-02 |
| AC-17 | Robustness documented | [Evidence](ROBUSTNESS_EVALUATION_PROTOCOL.md) | Check approved static-data scope and paired methodology | PASS | Secondary only |
| AC-18 | Generalization documented | [Evidence](GENERALIZATION_PROTOCOL.md) | Check independent group/source holdouts and shift scope | PASS | Secondary only |
| AC-19 | Statistics documented | [Evidence](validation/STATISTICAL_FEASIBILITY_QUALIFICATION.md) | Recalculate exact floor and inspect dependence and multiplicity | PASS | Real-service variance and sample adequacy unresolved |
| AC-20 | Multiobjective analysis documented | [Evidence](validation/UNCERTAINTY_AWARE_PARETO_PROTOCOL.md) | Check feasibility and uncertainty conventions | PASS | Pareto remains secondary to grid capacity |
| AC-21 | Reproducibility defined | [Evidence](validation/REFERENCE_WORKLOAD_QUALIFICATION.md) | Verify fixed seeds, initial configuration and trace-generation recipe | PASS | Final runtime host missing |
| AC-22 | Integrity policy defined | [Evidence](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Review attribution, evidence ownership and non-reuse clauses | PASS | Explicit sign-off pending |
| AC-23 | Risks documented | [Evidence](validation/RESEARCHER_DECISION_REGISTER.md) | Review standing risk register and new findings in Sections 3–6 | PASS | Resource, lineage and publication risks open |
| AC-24 | Traceability completed | [Evidence](RESEARCH_TRACEABILITY_MATRIX.md) | Map legacy OQs to P1–P4 and evidence in boundary draft | PASS | Freeze primary capacity choice |
| AC-25 | Publication strategy documented | [Evidence](validation/JOURNAL_AND_VOUCHER_VERIFICATION.md) | Check identity and conditional publication policy | PASS | Individual voucher unverified |
| AC-26 | AETHON independence assessed | [Evidence](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Require signed boundary, signed lineage attestation, independently governed experiment and declared reuse review | FAIL | Scientific and experimental independence unverified |
| AC-27 | Master protocol consolidated | [Master protocol](RESEARCH_PROTOCOL.md) | Confirm upstream protocol, retained Phase 01.3 lineage and this qualification report | PASS | Final agreed constraints not incorporated |
| AC-28 | Methodological audit completed | [Evidence](validation/RESOURCE_ISOLATION_VALIDATION.md) | Review launcher correction and resource-counter discrepancies | PASS | Hardware measurement gaps tracked |
| AC-29 | Regression checks passed | Section 7 | Execute all five baseline checks and new unit/integration tests | PASS | None for regression |
| AC-30 | Security audits executed | Section 7 | Run Bandit, dependency audit, unsuppressed review and staged secret hook | PASS | Unpublished local package excluded from registry lookup |
| AC-31 | GitHub Actions passed | Section 7 | Verify final develop workflow by exact SHA after push | PASS | Evidence in exact-commit workflow |
| AC-32 | Development branch synchronized | Section 7 | Compare local HEAD with remote develop and preserve remote main | PASS | Query after push |
| AC-33 | Phase report generated | This report | Check required report and 40 unique criteria | PASS | None |
| AC-34 | Researcher approval obtained | [Evidence](validation/RESEARCHER_DECISION_REGISTER.md) | Require explicit approval separate from synthetic service authorization | PENDING | Final approval pending |
| OR-01 | Freeze operational estimands | [Evidence](validation/OPERATIONAL_ESTIMAND_SPECIFICATION.md) | Review finite grid, censoring and directional contrast | PENDING | Freeze estimand and scope |
| OR-02 | Qualify harness and enforced resource boundaries | [Evidence](validation/RESOURCE_ISOLATION_VALIDATION.md) | Inspect actual PID, topology, affinity, throttling, descendant memory and pipe bottleneck | PENDING | Exact two-core equivalence and peak commit semantics unresolved |
| OR-03 | Verify legal independent lineage and artifact separation | [Evidence](validation/DATASET_LINEAGE_AUDIT_REPORT.md) | Require immutable source, rights, controlled custody and overlap attestation | BLOCKED | Researcher awaits sources and authorized AETHON manifest |
| OR-04 | Freeze SLO and adequate inferential budget | [Evidence](validation/STATISTICAL_FEASIBILITY_QUALIFICATION.md) | Check candidate SLO, session uncertainty and contingency budget | PENDING | Confirm limits and actual evidence with target service |
| OR-05 | Verify independent security constraints | [Evidence](validation/DATASET_ADMISSION_MATRIX.md) | Verify independent admitted SQC and correctly bounded FPR/recall | BLOCKED | No authorized primary security evidence |
| OR-06 | Approve separate contribution and publication boundaries | [Evidence](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Confirm evidence ownership and publication boundaries explicitly | PENDING | Investigator sign-off and AC-26 evidence |

**32 PASS, 5 PENDING, 2 BLOCKED, 1 FAIL.**

## 9. Publication and closure

Preserve “Operational Reliability of Lightweight Prompt Injection Detectors Under Resource-Constrained CPU Workloads: An Empirical Benchmark.” The Journal of Advances in Artificial Intelligence remains conditional and individual voucher terms are unverified. The researcher must decide the permitted source scope and custodian evidence, the claims boundary, the host/cap criteria and the SLO and sample budget. If independent lineage and a distinct publication claim cannot be supported, recommend an explicitly declared AETHON extension so that prior work and new operational evidence receive clear attribution. The final scientific protocol has not been approved. Phase 02 remains unopened.
