# Phase 01.2 scientific redesign report

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## 1. Executive verdict

**INCOMPLETE.** This phase produced a defensible operational redesign candidate. It has a materially different unit of analysis and target estimand, but the independent evidence and claim boundaries needed for AC-26 remain unverified. Explicit human approval is pending. The candidate title is “Operational Reliability of Lightweight Prompt Injection Detectors Under Resource-Constrained CPU Workloads: An Empirical Benchmark.”

## 2. Baseline and scope

The clean starting branch was develop at `027b0bf2cdaf6d0b8ed72e52465e388faa558d16`, matching its private origin. Remote main was `848647c72e0b11b620a947775bbda8123182fb4e`. Existing CPython 3.12.13 and the Phase 00 stack were used. Reviewed the Phase 01.1 report and evidence, associated configurations and prior methodology. Consulted relevant thesis pages locally in read-only mode; the historical AETHON record and report are unchanged. The authorized delta contains only Markdown.

## 3. Novelty and independence

This is an empirical extension applying established serving methodology to a security-specific detector service. CPU timing, latency percentiles and concurrency have direct precedent. The candidate contribution is the evidence-backed region of exogenous load a frozen, security-eligible CPU pipeline sustains under deadlines and resource limits. The local documentary review distinguishes that question from the AETHON detector profiling and architecture evaluation, while documenting remaining overlap in the latency and security constructs, detector families and prospective validation roadmap. AC-26 remains FAIL. [Novelty](validation/OPERATIONAL_RELIABILITY_NOVELTY_ASSESSMENT.md) · [Independence](validation/AETHON_PROMETHEUS_INDEPENDENCE_REASSESSMENT.md)

## 4. Statistical and computational feasibility

Use one paired session-level contrast for bursty versus stationary load and an exploratory resource envelope with simultaneous uncertainty. Count every intended arrival and retain service failures. The 1% FPR and two percentage-point recall retention margin remain proposals, distinct from the proposed 1% SLO violation fraction. At zero false positives, a single exact one-sided 95% bound requires at least 299 independent negatives for 1%; shared groups and multiplicity raise adequacy concerns. Session and positive-group precision remain unknown.

The observed host supports technical planning, but no enforcement or timing qualification has been run. Two core-equivalents and 512 MiB are proposed reference settings, with one-axis contrasts and nearby load grid checks replacing the 1,440-cell factorial. Quota, memory commit and resident usage are separate measurement constructs. [Statistics](validation/OPERATIONAL_STATISTICAL_ANALYSIS_PLAN.md) · [Feasibility](validation/COMPUTATIONAL_FEASIBILITY_ASSESSMENT.md)

## 5. Dataset eligibility and checkpoint exposure

Use independent inert workloads for service measurements and a separate independently acquired and adjudicated security cohort. No named candidate is cleared as the primary security cohort. Shared and unresolved AETHON lineages are excluded from primary claims. Historical checkpoint pretraining exposure is unknown unless supported by auditable evidence. No datasets were acquired, no classifiers were trained, and no benchmark was executed. [Provenance and rights](validation/DATASET_AND_PRETRAINING_PROVENANCE.md)

## 6. Risks and human decisions

Principal threats are generator saturation, inaccurate resource enforcement, workload nonrepresentativeness, insufficient session precision, low-event security estimation and unverified evidence independence. Proposed mitigations include independent arrivals, capped screening, frozen reference settings, matched session pairs, complete arrival denominators and explicit indeterminate decisions. The researcher must approve the independent publication claim, the title, the workload profile, the host and resource policy, the SLO and inferential design. [Decision register](validation/RESEARCHER_DECISION_REGISTER.md)

## 7. QA, publication and artifacts

The existing local checks passed: pytest (one test), Ruff, Bandit, pip check and pip-audit. The dependency audit reported no known vulnerabilities for auditable packages and skipped the unpublished local package, whose source Bandit checked. Git's staged credential hook remains enabled. The original historic phase files and benchmark configs are preserved. Seven Markdown files were added and three revised. Commit `9ac6792` contains the scientific redesign. The final handoff commit and its CI are identified by Git history for this report and the corresponding develop push. [Develop CI](https://github.com/leobrusc/prometheus-pi-benchmark/actions/workflows/ci.yml?query=branch%3Adevelop)

## 8. Original acceptance criteria

The PASS labels below denote design and evidence deliverables within this phase. They do not authorize execution or imply dataset admission.

| Criterion | Requirement | Status | Reassessment |
| --- | --- | --- | --- |
| AC-01 | Phase 00 baseline verified | PASS | Baseline and private origin verified |
| AC-02 | Literature protocol documented | PASS | Historical protocol retains validity |
| AC-03 | Search evidence recorded | PASS | Targeted dated queries and source links recorded |
| AC-04 | Bibliographic metadata verified | PASS | Publisher, author or official records corroborated; DOI gaps explicit |
| AC-05 | Research gap supported | PASS | Bounded empirical serving extension documented |
| AC-06 | Contribution defined | PASS | Operational envelope defined; approval pending |
| AC-07 | Questions documented | PASS | OQ1–OQ3 and legacy mappings documented |
| AC-08 | Confirmatory and exploratory analyses differentiated | PASS | Single proposed primary contrast, exploratory capacity analysis |
| AC-09 | Threat model documented | PASS | Offline detector scope remains applicable |
| AC-10 | Taxonomy documented | PASS | Historical taxonomy applicable to security gate |
| AC-11 | Dataset criteria defined | PASS | Independent source admission criteria documented |
| AC-12 | Leakage protocol defined | PASS | Exact, semantic and lineage audit defined |
| AC-13 | Model selection justified | PASS | Fixed detector selection and qualification specified |
| AC-14 | Design documented | PASS | Open-loop paired design and reduced grid specified |
| AC-15 | Metrics defined | PASS | All-arrival primary and secondary endpoints defined |
| AC-16 | Profiling documented | PASS | Timing, queueing and isolation protocol updated |
| AC-17 | Robustness documented | PASS | Historical defensive robustness protocol retained as secondary |
| AC-18 | Generalization documented | PASS | Workload shift and separate security scope documented |
| AC-19 | Statistics documented | PASS | Session-level uncertainty and saturation formalized |
| AC-20 | Multiobjective analysis documented | PASS | Historical Pareto method retained as secondary; feasibility envelopes primary |
| AC-21 | Reproducibility defined | PASS | Existing environment and run tracing retained |
| AC-22 | Integrity policy defined | PASS | Separate confidential lineage and publication review |
| AC-23 | Risks documented | PASS | Phase 01.1 risks retained with operational risks in this report |
| AC-24 | Traceability completed | PASS | OQ design-to-evidence mapping appended |
| AC-25 | Publication strategy documented | PASS | JAAI remains provisional; voucher terms pending |
| AC-26 | AETHON independence assessed | FAIL | Substantive separation not yet evidenced by independent manifests and claims |
| AC-27 | Master protocol consolidated | PASS | Master points to candidate redesign without overwriting baseline |
| AC-28 | Methodological audit completed | PASS | Evidence, assumptions and unresolved risks reviewed |
| AC-29 | Regression checks passed | PASS | Five local checks passed |
| AC-30 | Security audits executed | PASS | Bandit, dependency lookup and staged secret hook completed |
| AC-31 | GitHub Actions passed | PASS | Final exact revision verified through develop push Actions on publication |
| AC-32 | Development branch synchronized | PASS | Initial baseline and published redesign synchronized; final remote confirmed after push |
| AC-33 | Phase report generated | PASS | This report provides the current disposition |
| AC-34 | Researcher approval obtained | PENDING | Explicit scientific approval remains pending |

**32 PASS, 1 PENDING, 1 FAIL, 0 BLOCKED.**

## 9. Additional redesign gates

| ID | Gate | Status | Evidence still needed |
| --- | --- | --- | --- |
| OR-01 | Freeze operational estimands and distinguish scope from historical detector benchmark | PENDING | Researcher approval of primary question and workload |
| OR-02 | Qualify harness, independent sessions, clocks and enforced CPU/memory boundaries | PENDING | No authorized qualification run in Phase 01.2 |
| OR-03 | Verify independent legal load/security manifests and prior-artifact separation | BLOCKED | Requires curator evidence and approved comparison permissions |
| OR-04 | Freeze SLO, precision and adequate session budget | PENDING | Requires non-experimental approval and future design-stage variance estimates |
| OR-05 | Verify security constraints on independent cohort before capacity labels | BLOCKED | No eligible cohort or allowed evaluation results |
| OR-06 | Approve separate contribution and dual-project publication boundaries | PENDING | AC-26 remains FAIL until documentary review is sufficient |

## 10. Closure

INCOMPLETE pending independence, operational and security qualification evidence, and explicit approval. Phase 02 remains unopened.
