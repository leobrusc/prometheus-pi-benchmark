# Phase 01.3 qualification report

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## 1. Executive verdict

**INCOMPLETE.** The empirical extension remains centered on operational reliability. Scientific independence remains unproven. The local synthetic pilot established several measurement and resource-control mechanisms, while reference-service capacity and security evidence are still missing.

## 2. Baseline and confidentiality

The clean develop worktree started at `ffc3c1dd1ef46854c34774d6f637456f1d472302`. Origin reported a private repository, the same develop SHA, and main at `848647c72e0b11b620a947775bbda8123182fb4e`. CPython 3.12.13 and the existing environment were used. Reviewed the mandated Phase 01.1 and 01.2 documents and consulted relevant AETHON pages locally through the existing isolated PDF reader. No thesis, protected path, confidential hashes or unpublished results are part of the submitted delta.

## 3. Scientific and publication boundary

The claims register reserves architecture, historical transfer, over-defense and detector timing evidence to AETHON. PROMETHEUS proposes a matched operational capacity claim and separately qualified support. The investigator must confirm the boundary and both projects' publication inventories. AC-26 remains FAIL. The title “Operational Reliability of Lightweight Prompt Injection Detectors Under Resource-Constrained CPU Workloads: An Empirical Benchmark” remains the candidate title. JAAI is conditional; individual voucher conditions remain unconfirmed. [Claims agreement](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md)

## 4. Proposed primary estimand and statistical feasibility

Use the feasible maximum tested offered rate under simultaneous security, resource, deadline and queue constraints. The proposed directional contrast is stationary minus bursty capacity under matched mean offered load, with independent paired session blocks and no request-level pseudoreplication. Infeasible, indeterminate and range-limited results are distinct. The proposed reference is CPU batch 1, two equivalent cores, 512 MiB committed memory, deadline 10 ms, at most 5% deadline misses, FPR at most 1%, 2 pp recall retention margin and 95% confidence. The original fixed-rate deadline contrast becomes supporting analysis if approved. The minimum negative count remains 299 for a single zero-FP exact bound at 1%. Cohort and session precision remain unknown. [Estimand](validation/OPERATIONAL_ESTIMAND_SPECIFICATION.md) · [Statistical feasibility](validation/STATISTICAL_FEASIBILITY_QUALIFICATION.md)

## 5. Dataset and model provenance

SQC and OWC roles were specified with separate admission and audit rules. No sources were acquired or processed. A primary security corpus, annotated lineage and AETHON custodian attestation remain unavailable. A controlled-training classical pipeline is recommended for confirmation. Compact Transformers with unknown pretraining exposure are conditional supplemental comparators. [Lineage](validation/DATASET_LINEAGE_QUALIFICATION.md)

## 6. Empirical hardware and infrastructure qualification

The researcher explicitly authorized the local synthetic pilot. Observed Windows 11 Pro, 12 physical cores, 14 logical CPUs and 31.46 GiB RAM. Clock checks found zero backward steps. All 3,600 intended replay arrivals were reconciled, including timeouts, late results and rejections. The synthetic generator met delay gates up to 500 offered requests/s during short replays. The disposable-child CPU control produced measurable throttling and the 512 MiB job commit cap rejected an over-cap allocation. Two-core equivalence, real service isolation and peak resident memory are unqualified. Reported sample metrics are instrumentation evidence only. No classifier training, definitive benchmark, new deep-learning dependencies or changes to administrative settings occurred. [Pilot protocol](validation/INFRASTRUCTURE_PILOT_PROTOCOL.md) · [Observed results](validation/HARDWARE_QUALIFICATION_REPORT.md)

## 7. Budget, software QA and Git

Estimated wall times including 20% contingency are 4.32, 23.04 and 72 hours for 72, 384 and 1,200 sessions, excluding screening and security model development. Compute and storage figures are planning estimates. Local pytest (one test), Ruff, Bandit, pip check and pip-audit passed. The dependency lookup skipped the unpublished local package; Bandit assessed its source. The staged credential check remains active. The Phase 01.3 delta adds eight Markdown files and revises the researcher decision register. Commit `fb07763` contains the core qualification artifacts. This report's path history identifies the final handoff revision and corresponding exact-SHA CI run. [Budget](validation/COMPUTATIONAL_BUDGET_ESTIMATION.md) · [Develop Actions](https://github.com/leobrusc/prometheus-pi-benchmark/actions/workflows/ci.yml?query=branch%3Adevelop)

## 8. Acceptance and verification ledger

The historical AC labels assess documentation and verified actions within their original scope. Operational evidence required for execution is represented by OR-01–OR-06.

| ID | Requirement | Evidence | Verification procedure | Status | Remaining dependency |
| --- | --- | --- | --- | --- | --- |
| AC-01 | Phase 00 baseline verified | [Evidence](PHASE_01_2_SCIENTIFIC_REDESIGN_REPORT.md) | Compare baseline HEAD, both remote refs and visibility | PASS | None |
| AC-02 | Literature protocol documented | [Evidence](LITERATURE_REVIEW_PROTOCOL.md) | Inspect search/screening rules and coverage limits | PASS | None |
| AC-03 | Search evidence recorded | [Evidence](validation/OPERATIONAL_RELIABILITY_NOVELTY_ASSESSMENT.md) | Check dated queries and publisher-linked evidence | PASS | Ranked coverage remains bounded |
| AC-04 | Bibliographic metadata verified | [Evidence](references/literature_matrix.csv) | Cross-check metadata and linked bibliographic entries | PASS | No new literature priority claim |
| AC-05 | Research gap supported | [Evidence](validation/OPERATIONAL_RELIABILITY_NOVELTY_ASSESSMENT.md) | Compare established CPU-serving scope to proposed envelope | PASS | External novelty only |
| AC-06 | Contribution defined | [Evidence](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Map every claim to owner, unit and evidence | PASS | Investigator sign-off |
| AC-07 | Questions documented | [Evidence](validation/WORKLOAD_DESIGN_SPECIFICATION.md) | Map operational questions to endpoints and corpus roles | PASS | Freeze proposed questions |
| AC-08 | Confirmatory and exploratory analyses differentiated | [Evidence](validation/OPERATIONAL_ESTIMAND_SPECIFICATION.md) | Identify directional hypothesis and supporting analysis | PASS | Approval before evaluation |
| AC-09 | Threat model documented | [Evidence](THREAT_MODEL.md) | Inspect classifier and application boundaries | PASS | None for current offline scope |
| AC-10 | Taxonomy documented | [Evidence](ATTACK_TAXONOMY.md) | Inspect taxonomy and static benchmark boundaries | PASS | None for current scope |
| AC-11 | Dataset criteria defined | [Evidence](validation/DATASET_LINEAGE_QUALIFICATION.md) | Check licensing and eligibility requirements against candidate records | PASS | No primary corpus admitted |
| AC-12 | Leakage protocol defined | [Evidence](validation/DATASET_LINEAGE_QUALIFICATION.md) | Verify proposed provenance, exact/near-match and group rules | PASS | Custodian and manifests pending |
| AC-13 | Model selection justified | [Evidence](validation/DATASET_LINEAGE_QUALIFICATION.md) | Check controlled-classical and supplemental model rationale | PASS | No candidate fitted or frozen |
| AC-14 | Design documented | [Evidence](validation/OPERATIONAL_ESTIMAND_SPECIFICATION.md) | Verify finite-grid target, pairing and failure handling | PASS | Rate grid and tolerances open |
| AC-15 | Metrics defined | [Evidence](validation/OPERATIONAL_ESTIMAND_SPECIFICATION.md) | Check offered/accepted/completed/timely denominators | PASS | Freeze limits |
| AC-16 | Profiling documented | [Evidence](validation/HARDWARE_QUALIFICATION_REPORT.md) | Check clock, queue, caps and measurement semantics | PASS | Reference timing qualification not complete |
| AC-17 | Robustness documented | [Evidence](ROBUSTNESS_EVALUATION_PROTOCOL.md) | Check approved static-data scope and paired methodology | PASS | Secondary only |
| AC-18 | Generalization documented | [Evidence](GENERALIZATION_PROTOCOL.md) | Check independent group/source holdouts and shift scope | PASS | Secondary only |
| AC-19 | Statistics documented | [Evidence](validation/STATISTICAL_FEASIBILITY_QUALIFICATION.md) | Recalculate independent rare-event floors and examine block procedure | PASS | Power and precision require design-stage data |
| AC-20 | Multiobjective analysis documented | [Evidence](validation/UNCERTAINTY_AWARE_PARETO_PROTOCOL.md) | Check feasibility and uncertainty conventions | PASS | Pareto remains secondary to grid capacity |
| AC-21 | Reproducibility defined | [Evidence](REPRODUCIBILITY.md) | Verify locked environment, trace and manifests | PASS | Operational harness requires reproducibility evidence |
| AC-22 | Integrity policy defined | [Evidence](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Review attribution and reuse clauses | PASS | Sign-off pending |
| AC-23 | Risks documented | [Evidence](RESEARCH_RISK_REGISTER.md) | Review residual risks against this report and OR gates | PASS | Track actual extant risks |
| AC-24 | Traceability completed | [Evidence](RESEARCH_TRACEABILITY_MATRIX.md) | Map legacy OQs to P1–P4 and evidence in boundary draft | PASS | Freeze primary capacity choice |
| AC-25 | Publication strategy documented | [Evidence](validation/JOURNAL_AND_VOUCHER_VERIFICATION.md) | Check identity and conditional publication policy | PASS | Individual voucher unverified |
| AC-26 | AETHON independence assessed | [Evidence](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Compare AETHON source pages and require custody/lineage attestation | FAIL | Scientific and experimental separation unverified |
| AC-27 | Master protocol consolidated | [Evidence](RESEARCH_PROTOCOL.md) | Confirm master historical protocol plus staged operational qualification | PASS | Incorporate approved choices after sign-off |
| AC-28 | Methodological audit completed | [Evidence](PHASE_01_METHODOLOGICAL_AUDIT.md) | Compare prior finding dispositions to empirically observed probe limits | PASS | Retain outstanding fixes |
| AC-29 | Regression checks passed | Sections 6–7 of this report | Execute local pytest, Ruff, Bandit, pip check and pip-audit | PASS | None for local checks |
| AC-30 | Security audits executed | Sections 6–7 of this report | Run Bandit and dependency audit, and apply staged credential hook | PASS | Unpublished local distribution excluded from registry lookup |
| AC-31 | GitHub Actions passed | Sections 6–7 of this report | Verify exact final SHA's develop Actions conclusion after publishing | PASS | Evidence attached through final workflow run |
| AC-32 | Development branch synchronized | Sections 6–7 of this report | Compare exact local and remote develop and protected main | PASS | Verify after push |
| AC-33 | Phase report generated | Sections 6–7 of this report | Check this report and 40 criterion identifiers | PASS | None |
| AC-34 | Researcher approval obtained | [Evidence](validation/RESEARCHER_DECISION_REGISTER.md) | Require recorded explicit scientific approval | PENDING | No approval obtained |
| OR-01 | Freeze operational estimands | [Specification](validation/OPERATIONAL_ESTIMAND_SPECIFICATION.md) | Cross-check candidate target and hypothesis against scope | PENDING | Researcher approval and freeze |
| OR-02 | Qualify harness and enforced resource boundaries | [Observed checks](validation/HARDWARE_QUALIFICATION_REPORT.md) | Check request conservation, clock, lag, cap readback and over-cap behavior | PENDING | Two-core equivalent allocation and fresh isolated real-service measurement remain unverified |
| OR-03 | Verify legal independent lineage and artifact separation | [Lineage](validation/DATASET_LINEAGE_QUALIFICATION.md) | Require rights, revision, audited cohorts and custodian attestation | BLOCKED | No authorization for data acquisition and no independent manifest |
| OR-04 | Freeze SLO and adequate inferential budget | [Statistics](validation/STATISTICAL_FEASIBILITY_QUALIFICATION.md) | Review planning estimates and validate interval coverage under design assumptions | PENDING | Approve margins, SLO and design-stage variability |
| OR-05 | Verify independent security constraints | [Rare-event analysis](validation/RARE_EVENT_STATISTICAL_ANALYSIS.md) | Verify frozen scoring against eligible SQC and directionally valid bounds | BLOCKED | SQC acquisition, approval and valid verification evidence |
| OR-06 | Approve separate contribution and publication boundaries | [Boundary agreement](validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Compare claims, cited evidence, publication inventories and reuse terms | PENDING | Investigator approval and AC-26 evidence |

Original criteria: **32 PASS, 1 PENDING, 1 FAIL, 0 BLOCKED**. Operational gates: **4 PENDING, 2 BLOCKED**.

## 9. Remaining decisions and stop condition

Approve claim boundaries and disclosure, SQC acquisition and private lineage verification, reference runtime and resource policy, primary contrast and practical effect, SLOs and final budget. Only the synthetic pilot was explicitly authorized and executed. AC-34 remains PENDING. Phase 02 remains unopened and no main merge occurred. [Decision register](validation/RESEARCHER_DECISION_REGISTER.md)
