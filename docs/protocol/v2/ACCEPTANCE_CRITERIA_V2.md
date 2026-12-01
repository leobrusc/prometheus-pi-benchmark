# Scientific acceptance criteria

## A. Historical matrix

The immutable source is [Phase 01.4 §8](../../PHASE_01_4_CLOSURE_REPORT.md#8-acceptance-ledger). It records **32 PASS, 5 PENDING, 2 BLOCKED, 1 FAIL**. The six OR gates are included in the 40 scientific entries. Technical IQ-02 criteria are separate.

| ID | Original definition | Historical status | Historical evidence | Historical dependency |
| --- | --- | --- | --- | --- |
| AC-01 | Phase 00 baseline verified | PASS | [Phase 01.3 report](../../PHASE_01_3_QUALIFICATION_REPORT.md) | None |
| AC-02 | Literature protocol documented | PASS | [Evidence](../../LITERATURE_REVIEW_PROTOCOL.md) | None |
| AC-03 | Search evidence recorded | PASS | [Evidence](../../validation/OPERATIONAL_RELIABILITY_NOVELTY_ASSESSMENT.md) | Ranked coverage remains bounded |
| AC-04 | Bibliographic metadata verified | PASS | [Evidence](../../references/literature_matrix.csv) | No new literature priority claim |
| AC-05 | Research gap supported | PASS | [Evidence](../../validation/OPERATIONAL_RELIABILITY_NOVELTY_ASSESSMENT.md) | External novelty only |
| AC-06 | Contribution defined | PASS | [Evidence](../../validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Explicit agreement pending |
| AC-07 | Questions documented | PASS | [Evidence](../../validation/WORKLOAD_DESIGN_SPECIFICATION.md) | Freeze proposed questions |
| AC-08 | Confirmatory and exploratory analyses differentiated | PASS | [Evidence](../../validation/OPERATIONAL_ESTIMAND_SPECIFICATION.md) | Approval before evaluation |
| AC-09 | Threat model documented | PASS | [Evidence](../../THREAT_MODEL.md) | None for current offline scope |
| AC-10 | Taxonomy documented | PASS | [Evidence](../../ATTACK_TAXONOMY.md) | None for current scope |
| AC-11 | Dataset criteria defined | PASS | [Evidence](../../validation/DATASET_ADMISSION_MATRIX.md) | No primary SQC admitted |
| AC-12 | Leakage protocol defined | PASS | [Evidence](../../validation/DATASET_LINEAGE_AUDIT_REPORT.md) | Audit execution unauthorized pending manifest |
| AC-13 | Model selection justified | PASS | [Evidence](../../validation/DATASET_LINEAGE_QUALIFICATION.md) | No detector fitted |
| AC-14 | Design documented | PASS | [Evidence](../../validation/REFERENCE_WORKLOAD_QUALIFICATION.md) | Only synthetic qualification |
| AC-15 | Metrics defined | PASS | [Evidence](../../validation/END_TO_END_INSTRUMENTATION_REPORT.md) | SLO values proposed |
| AC-16 | Profiling documented | PASS | [Evidence](../../validation/RESOURCE_ISOLATION_VALIDATION.md) | Reference equivalence remains open under OR-02 |
| AC-17 | Robustness documented | PASS | [Evidence](../../ROBUSTNESS_EVALUATION_PROTOCOL.md) | Secondary only |
| AC-18 | Generalization documented | PASS | [Evidence](../../GENERALIZATION_PROTOCOL.md) | Secondary only |
| AC-19 | Statistics documented | PASS | [Evidence](../../validation/STATISTICAL_FEASIBILITY_QUALIFICATION.md) | Real-service variance and sample adequacy unresolved |
| AC-20 | Multiobjective analysis documented | PASS | [Evidence](../../validation/UNCERTAINTY_AWARE_PARETO_PROTOCOL.md) | Pareto remains secondary to grid capacity |
| AC-21 | Reproducibility defined | PASS | [Evidence](../../validation/REFERENCE_WORKLOAD_QUALIFICATION.md) | Final runtime host missing |
| AC-22 | Integrity policy defined | PASS | [Evidence](../../validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Explicit sign-off pending |
| AC-23 | Risks documented | PASS | [Evidence](../../validation/RESEARCHER_DECISION_REGISTER.md) | Resource, lineage and publication risks open |
| AC-24 | Traceability completed | PASS | [Evidence](../../RESEARCH_TRACEABILITY_MATRIX.md) | Freeze primary capacity choice |
| AC-25 | Publication strategy documented | PASS | [Evidence](../../validation/JOURNAL_AND_VOUCHER_VERIFICATION.md) | Individual voucher unverified |
| AC-26 | AETHON independence assessed | FAIL | [Evidence](../../validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Scientific and experimental independence unverified |
| AC-27 | Master protocol consolidated | PASS | [Master protocol](../../RESEARCH_PROTOCOL.md) | Final agreed constraints not incorporated |
| AC-28 | Methodological audit completed | PASS | [Evidence](../../validation/RESOURCE_ISOLATION_VALIDATION.md) | Hardware measurement gaps tracked |
| AC-29 | Regression checks passed | PASS | Section 7 | None for regression |
| AC-30 | Security audits executed | PASS | Section 7 | Unpublished local package excluded from registry lookup |
| AC-31 | GitHub Actions passed | PASS | Section 7 | Evidence in exact-commit workflow |
| AC-32 | Development branch synchronized | PASS | Section 7 | Query after push |
| AC-33 | Phase report generated | PASS | This report | None |
| AC-34 | Researcher approval obtained | PENDING | [Evidence](../../validation/RESEARCHER_DECISION_REGISTER.md) | Final approval pending |
| OR-01 | Freeze operational estimands | PENDING | [Evidence](../../validation/OPERATIONAL_ESTIMAND_SPECIFICATION.md) | Freeze estimand and scope |
| OR-02 | Qualify harness and enforced resource boundaries | PENDING | [Evidence](../../validation/RESOURCE_ISOLATION_VALIDATION.md) | Exact two-core equivalence and peak commit semantics unresolved |
| OR-03 | Verify legal independent lineage and artifact separation | BLOCKED | [Evidence](../../validation/DATASET_LINEAGE_AUDIT_REPORT.md) | Researcher awaits sources and authorized AETHON manifest |
| OR-04 | Freeze SLO and adequate inferential budget | PENDING | [Evidence](../../validation/STATISTICAL_FEASIBILITY_QUALIFICATION.md) | Confirm limits and actual evidence with target service |
| OR-05 | Verify independent security constraints | BLOCKED | [Evidence](../../validation/DATASET_ADMISSION_MATRIX.md) | No authorized primary security evidence |
| OR-06 | Approve separate contribution and publication boundaries | PENDING | [Evidence](../../validation/SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) | Investigator sign-off and AC-26 evidence |

## B. SPR-02 candidate matrix

Each original definition and status is paired by ID with view A. DOCUMENTED and OBSERVED identify the scope of current support and do not promote a scientific gate. The proposed protocol and all prospective applicability decisions require researcher approval. For the unchanged legacy rows, the historical document remains the evidence basis.

| ID | Candidate requirement | Revision rationale and evidence | Proposed status | Dependency | Approval |
| --- | --- | --- | --- | --- | --- |
| AC-01 | Verify the SPR-02 baseline | Consolidated report in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | OBSERVED | Keep exact branch and environment evidence | Researcher protocol sign-off |
| AC-02 | Literature protocol documented | Retain scoped historical method. [Evidence](../../LITERATURE_REVIEW_PROTOCOL.md) | HISTORICAL PASS | None | Researcher protocol sign-off |
| AC-03 | Record bounded public evidence | Extension assessment in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Coverage bounded | Researcher protocol sign-off |
| AC-04 | Distinguish verified metadata from reading depth | Extension assessment in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Complete venue bibliography before submission | Researcher protocol sign-off |
| AC-05 | Substantiate application-specific incremental scope | Extension assessment in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Novelty review and new evidence | Researcher protocol sign-off |
| AC-06 | Declare and delimit incremental claims | Claims boundary in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Investigator sign-off | Researcher protocol sign-off |
| AC-07 | Trace RQ1–RQ5 to estimands | Questions in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Freeze questions | Researcher protocol sign-off |
| AC-08 | Register one directional capacity hypothesis | Questions in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Approve margin and inferential target | Researcher protocol sign-off |
| AC-09 | Threat model documented | Retain scoped historical method. [Evidence](../../THREAT_MODEL.md) | HISTORICAL PASS | None for current offline scope | Researcher protocol sign-off |
| AC-10 | Taxonomy documented | Retain scoped historical method. [Evidence](../../ATTACK_TAXONOMY.md) | HISTORICAL PASS | None for current scope | Researcher protocol sign-off |
| AC-11 | Define role-specific eligibility and reuse | Dataset governance in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Admission remains separate | Researcher protocol sign-off |
| AC-12 | Define group-aware leakage and custody controls | Dataset governance in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Future lineage audit | Researcher protocol sign-off |
| AC-13 | Justify a fixed controlled panel | Experimental design in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Panel and feasibility approval | Researcher protocol sign-off |
| AC-14 | Freeze matched, randomized finite grid | Experimental design in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Qualification and pilot | Researcher protocol sign-off |
| AC-15 | Define intended-arrival and security denominators | Operational estimands in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Freeze tolerances | Researcher protocol sign-off |
| AC-16 | Attribute serving resource charge separately | Resource accounting in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Complementary qualification | Researcher protocol sign-off |
| AC-17 | Robustness documented | Retain scoped historical method. [Evidence](../../ROBUSTNESS_EVALUATION_PROTOCOL.md) | HISTORICAL PASS | Secondary only | Researcher protocol sign-off |
| AC-18 | Generalization documented | Retain scoped historical method. [Evidence](../../GENERALIZATION_PROTOCOL.md) | HISTORICAL PASS | Secondary only | Researcher protocol sign-off |
| AC-19 | Project adjusted bounds to capacity and contrast | Statistical analysis in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Coverage and sample precision | Researcher protocol sign-off |
| AC-20 | Use three-way decision and secondary Pareto | Feasibility in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Valid joint bounds | Researcher protocol sign-off |
| AC-21 | Trace lock, execution and redacted release | Experimental design in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Final versions pending | Researcher protocol sign-off |
| AC-22 | Specify attribution and disclosures | Publication integrity in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Investigator reconciliation | Researcher protocol sign-off |
| AC-23 | Track validity risks and owners | Risk register in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Risk resolution | Researcher protocol sign-off |
| AC-24 | Trace R2 requirements and retained history | Traceability in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Update at freeze | Researcher protocol sign-off |
| AC-25 | Retain conditional editorial target | Publication integrity in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Individual terms unverified | Researcher protocol sign-off |
| AC-26 | Historical requirement retained; propose AC-26-R2 | Extension and claims in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | FAIL | Historical outcome stands | Researcher protocol sign-off |
| AC-27 | Consolidate versioned candidate | Research protocol v2 in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Researcher review | Researcher protocol sign-off |
| AC-28 | Review R2 risks and evidence gaps | Consolidated report in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Future gates remain | Researcher protocol sign-off |
| AC-29 | Run five engineering checks | Consolidated report in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | OBSERVED | Preserve audit scope | Researcher protocol sign-off |
| AC-30 | Review secrets and security scan | Consolidated report in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | OBSERVED | Package coverage limit | Researcher protocol sign-off |
| AC-31 | Verify exact SPR-02 SHA in CI | Consolidated report in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Private develop workflow | Researcher protocol sign-off |
| AC-32 | Verify exact remote develop and main | Consolidated report in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | After publication | Researcher protocol sign-off |
| AC-33 | Publish the consolidated revision report | Consolidated report in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | DOCUMENTED | Human review | Researcher protocol sign-off |
| AC-34 | Obtain explicit SPR-02 approval | Decision register in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Researcher signature | Researcher protocol sign-off |
| OR-01 | Freeze paired capacity design | Questions in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Protocol sign-off | Researcher protocol sign-off |
| OR-02 | Qualify sibling resource boundary and harness | Resource accounting in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Separate authorization | Researcher protocol sign-off |
| OR-03 | Verify legal and independent source lineage | Dataset governance in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | BLOCKED | Eligible manifest and attestation | Researcher protocol sign-off |
| OR-04 | Freeze SLO, precision and budget | Budget and precision in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Pilot and researcher decision | Researcher protocol sign-off |
| OR-05 | Verify independent security constraints | Sample-size plan in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | BLOCKED | Eligible locked evidence | Researcher protocol sign-off |
| OR-06 | Sign claim and publication boundaries | Claims boundary in the [evidence index](REQUIREMENTS_TRACEABILITY_MATRIX.md) | PENDING | Reconcile claim inventory | Researcher protocol sign-off |
| AC-26-R2 | Scientific differentiation, declared extension and non-redundant contribution | Candidate prospective replacement for the applicability of AC-26 | PENDING APPROVAL AND EVIDENCE | Signed claim map and disclosure, lawful attested lineage, original detector sessions, publication overlap review | Explicit researcher approval |

The original AC-26 tests independence and remains historically FAIL. Retaining its original applicability would leave the independence premise in force. The recommendation is a versioned prospective replacement after approval, retaining the original record and continuing to require new evidence for PROMETHEUS claims. Existing documentary scope and synthetic qualification support review. They leave record-level lineage, original experiments, publication reconciliation and human sign-off outstanding. AC-34 remains PENDING.
