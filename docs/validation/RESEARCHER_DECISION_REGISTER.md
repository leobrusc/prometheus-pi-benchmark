# Researcher decision register

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

All recommendations are PROPOSED. Each approval is PENDING.

| ID | Context | Decision scope | Alternatives | Recommendation | Evidence | Advantage | Limitation | If rejected | Dependency | Approval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D01 | Prior overlap | Contribution | Replication and extension; narrower transfer study | Replication and extension | [Record](SCIENTIFIC_NOVELTY_ASSESSMENT.md) | Defensible scope | Requires data and profiling adequacy | Reframe the study | AETHON and eligible data | PENDING |
| D02 | Profiling versus decision framing | Title | Keep current; adopt Security Under Constraints | Adopt candidate after scope approval | [Record](SCIENTIFIC_NOVELTY_ASSESSMENT.md) | Matches decision endpoint | May imply broad deployment scope | Retain working title | D01 | PENDING |
| D03 | Confidential comparative evidence | Independence | Independent redesign; declared linked extension; consolidate | Redesign with independent evidence | [Record](AETHON_INDEPENDENCE_ASSESSMENT.md) | Addresses publication risk | Requires a separate claim and cohort | AC-26 remains FAIL for current design | Claim-level and artifact-lineage review | PENDING |
| D04 | Paired locked H1 | Confirmatory contrast | Retain difference test; descriptive only | Retain conditional on adequacy | [Record](../HYPOTHESES.md) | Prevents test-driven selection | Conditional on fitted pair | Treat RQ1 as descriptive | D05–D07 | PENDING |
| D05 | Magnitude of missed injections | Practical recall margin | 0.01; 0.02; 0.05 | 0.02 with sensitivity | [Record](SAMPLE_SIZE_AND_PRECISION_ANALYSIS.md) | Interpretable absolute scale | Operational cost unknown | Recompute precision and power | Risk tolerance | PENDING |
| D06 | Rare benign alarms | FPR limit | 0.1%; 0.5%; 1% | 1% primary, conditional stricter sensitivity | [Record](RARE_EVENT_STATISTICAL_ANALYSIS.md) | More attainable support | Portability to target traffic uncertain | Replan negative cohorts | D07 and D12 | PENDING |
| D07 | Dependence and precision | Sample size | Group-based planning; descriptive downgrade | Simulate before freeze | [Record](SAMPLE_SIZE_AND_PRECISION_ANALYSIS.md) | Accounts for dependence | Requires pilot metadata | No formal claim below gate | D06, D12 | PENDING |
| D08 | Deployment diversity | Scenarios | Interactive; resource cap; throughput; stringent FPR | Interactive reference and others as sensitivity | [Record](DEPLOYMENT_SCENARIOS.md) | Explicit scope | Recall and throughput floors absent | Retain conditional cost reporting | D06, D09 | PENDING |
| D09 | Host and asset constraints | Budgets | Multiple tested ceilings; single reference profile | 10 ms, 256 MiB and 50 MiB interactive | [Record](OPERATIONAL_CONSTRAINTS_ANALYSIS.md) | Transparent resource target | Hardware-dependent | Choose budgets before test | Reference host | PENDING |
| D10 | Rare events and multiplicity | Statistics | Exact and cluster methods; descriptive only | One H1, exact independent bounds and cluster validation | [Record](RARE_EVENT_STATISTICAL_ANALYSIS.md) | Separates inferential tasks | Sparse clusters limit coverage | Downgrade infeasible analyses | D07 | PENDING |
| D11 | Correlated endpoints | Pareto | Empirical front alone; joint decision bounds | Report both and label indeterminate | [Record](UNCERTAINTY_AWARE_PARETO_PROTOCOL.md) | Makes uncertainty visible | Adjustment can be conservative | Report exploratory front only | D08, D10 | PENDING |
| D12 | Rights, lineage and negatives | Dataset eligibility | Eligible approved revisions; reject ambiguous sources | Source-specific rights and lineage checks | [Record](../DATASET_SPECIFICATION.md) | Protects validity | Counts and licenses pending | Narrow domains | Curator evidence | PENDING |
| D13 | Venue and voucher verification | Publication | JAAI; TMLR; JMLR | Keep JAAI provisional | [Record](JOURNAL_AND_VOUCHER_VERIFICATION.md) | Fits target schedule | Fees and indexing uncertain | Select alternative venue | Redacted voucher and institutional needs | PENDING |
| D14 | AC-26 and AC-34 | Closure | Keep incomplete; approve once gates met | Keep incomplete pending redesign | [Record](../PHASE_01_1_SCIENTIFIC_VALIDATION_REPORT.md) | Preserves scientific gate | Requires researcher input | Remain incomplete until overlap is resolved | D01–D13 and explicit approval | PENDING |

## Phase 01.2 decisions

Earlier entries remain historical. D01–D14 are pending. Decisions below govern the operational candidate when approved.

| ID | Decision | Options and recommendation | Evidence and trade-off | Dependency or consequence | Approval |
| --- | --- | --- | --- | --- | --- |
| D15 | Primary claim and title | Adopt the operational title and OQ1–OQ3, or retain the earlier detector-centered study as an explicitly linked extension | New estimand concerns service capacity; limits generality to the workload | D03 and claim-level review; rejection requires scope replacement | PENDING |
| D16 | Workload | Independently sourced traces or inert fixtures; recommend inert qualification followed by an independently justified reference workload | Repeatable fixture control with narrower external validity | Freeze arrival distributions and request mix | PENDING |
| D17 | Reference host | Controlled Windows profile or dedicated alternative; prefer the host that verifies actual enforcement and isolation | Current workstation CPU topology requires validation | Inadequate host caps limit claims to measured budgets | PENDING |
| D18 | Operating limits | Approve or revise D=50 ms, ε=1%, recall floor, minimum goodput and operational effect size | Magnitudes define decisions; candidate budgets are unvalidated | Without limits, capacity remains descriptive | PENDING |
| D19 | Security and lineage | Approve independent curator audit, separate held-out cohort and proposed FPR/recall rules | Resolves documentary independence and classification uncertainty | If unavailable, indeterminate security gate and AC-26 remains FAIL | PENDING |
| D20 | Execution and inference budget | Approve screening cap and fresh session precision budget | Session count limits uncertainty more directly than request count | If budget insufficient, narrow grid and claims | PENDING |
| D21 | Publication boundary and closure | Review redesigned claim inventory; declare linked extension if conceptual and artifact separation fail | Resolves remaining substantive overlap | Retain AC-34 PENDING until explicit approval | PENDING |

[Workload design](WORKLOAD_DESIGN_SPECIFICATION.md) · [Independence reassessment](AETHON_PROMETHEUS_INDEPENDENCE_REASSESSMENT.md)

## Phase 01.3 qualification decisions

Prior decisions remain historical. The researcher explicitly authorized the local infrastructure pilot only. This authorization does not approve scientific closure, data acquisition, or the candidate experimental design.

| ID | Decision | Recommendation | Required evidence and consequence | Status |
| --- | --- | --- | --- | --- |
| D22 | Claims boundary and contribution ownership | Approve the draft only after cross-project publication and artifact review | Without a verified boundary and independent SQC/OWC, AC-26 remains FAIL | PENDING |
| D23 | Primary estimand and directional contrast | Adopt stationary-minus-bursty capacity on a fixed grid and keep fixed-rate misses as supporting evidence | Freeze practical margin, rate resolution, burst schedule and censoring rules | PENDING |
| D24 | Acquisition and custodian authority | Approve independent SQC sourcing and a private overlap attestation; use inert OWC fixtures for qualification | Without evidence, OR-03 and OR-05 remain BLOCKED | PENDING |
| D25 | Model provenance | Use a controlled-training classical pipeline for confirmation and compact Transformers as conditional supplemental comparators | Establish training lineage, rights and fixed pipeline before science runs | PENDING |
| D26 | Synthetic instrumentation pilot | Local-only execution in the current environment with child-process controls | Authorized by researcher and executed; further reference qualification remains open | AUTHORIZED AND EXECUTED |
| D27 | Reference measurement environment | Use verified job-wide committed memory control and calibrate CPU placement/cycle share, with separate driver resources | Two equivalent cores and end-to-end timing isolation still need validation | PENDING |
| D28 | Limits, precision and resources | Confirm 10 ms, 5% deadline misses, 1% FPR, 0.02 recall margin, 95% coverage, session counts and grid budget | Unapproved thresholds cannot qualify an operational envelope | PENDING |
| D29 | Publication and closure | Retain candidate title and conditional JAAI path; approve protocol only after independent evidence gates | Confirm individual voucher terms and AC-34 explicitly | PENDING |

[Claims boundary](SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md) · [Pilot results](HARDWARE_QUALIFICATION_REPORT.md) · [Budget](COMPUTATIONAL_BUDGET_ESTIMATION.md)

## Phase 01.4 decisions and limits

| ID | Decision | Current status | Evidence or remaining dependency |
| --- | --- | --- | --- |
| D30 | Implement, version and run isolated synthetic reference service | AUTHORIZED AND EXECUTED | Local pipes, synthetic text and two-second sessions; child-only controls |
| D31 | Acquire a bounded candidate dataset | PENDING | Researcher elected to await source, revision and quantity definition |
| D32 | Run private AETHON lineage matching | PENDING | Researcher elected to await an authorized manifest; no data access or audit |
| D33 | Approve scientific claims separation and publication scope | PENDING | Requires explicit agreement, lineage attestations and evidence-lineage inventory |
| D34 | Freeze reference CPU and memory measurements | PENDING | CPU throttling observed; exact two-core equivalence and peak commit semantics unresolved |
| D35 | Confirm candidate deadline, miss ceiling, security thresholds and budget | PENDING | 10 ms/5% evaluated only on synthetic service; 1% FPR, 2 pp recall retention and 95% confidence remain proposed |
| D36 | Choose disposition if independent evidence cannot be supplied | PENDING | Prefer explicitly declared AETHON extension if independent source and claim evidence cannot be secured; confirm with researcher |
| D37 | Approve final scientific protocol and Phase 02 | PENDING | No final approval or Phase 02 authorization |

[Reference service](REFERENCE_SERVICE_SPECIFICATION.md) · [Claims separation](SCIENTIFIC_CLAIMS_BOUNDARY_AGREEMENT.md)

## IQ-01 researcher authorizations

| ID | Authorized scope | Status and boundary |
| --- | --- | --- |
| AUTH-01 | Preserve the current scientific title | AUTHORIZED; title retained verbatim |
| AUTH-02 | Diagnose WSL2, Linux and cgroups v2 | AUTHORIZED AND EXECUTED; read-only evidence |
| AUTH-03 | Install or configure WSL2 if needed, subject to prior confirmation of each administrative operation | CONDITIONAL; existing WSL2 works, no administrative action proposed or executed |
| AUTH-04 | Retain JAAI as the conditional publication destination | AUTHORIZED; individual voucher and publication still pending |

Active cgroup tests, Linux interpreter/dependency installation, a tracked workspace export or clone, and IQ-01 commit and push require separate decisions. AC-26 FAIL, AC-34 PENDING, Phase 01.4 INCOMPLETE and Phase 02 NOT AUTHORIZED are preserved. [IQ-01 report](../IQ_01_INFRASTRUCTURE_QUALIFICATION_REPORT.md)

## IQ-02 researcher authorizations

AUTH-01–AUTH-04 remain historical and in force. These IQ-02 permissions are confined to engineering.

| ID | Approved scope | Disposition |
| --- | --- | --- |
| AUTH-05 | Commit seven IQ-01 documents and decision register | Executed at 0ef886b4829f7f9469e763c3d9c7d7318c064c56 |
| AUTH-06 | Push IQ-01 to private develop and verify CI | Executed; exact-commit workflow passed |
| AUTH-07 | Install native user-local Linux uv if absent | Executed with verified official archive |
| AUTH-08 | Install exact isolated Linux CPython 3.12.13 | Executed; system Python preserved |
| AUTH-09 | Create dedicated ext4 workspace | Executed; original Windows workspace remains canonical |
| AUTH-10 | Transfer tracked code without credentials or data | Executed and verified per-file digests |
| AUTH-11 | Install existing dependencies in independent Linux venv | Executed with resolved Linux platform pins |
| AUTH-12 | Bounded delegated CPU controls | Approved for transient user units |
| AUTH-13 | Bounded delegated memory and accounting controls | Approved for disposable child allocations |
| AUTH-14 | Synthetic service and end-to-end tests on Linux | Approved for synthetic qualification |
| AUTH-15 | Portable instrumentation and tests | Probe and verification tests added; Windows service preserved |
| AUTH-16 | Commit, push and CI for IQ-02 on private develop | Approved, with final exact commit and workflow tracked |

Scientific approval and the 40 scientific criteria are unaffected. AC-26 FAIL, AC-34 PENDING, Phase 01.4 INCOMPLETE and Phase 02 NOT AUTHORIZED remain in force. The candidate title and conditional JAAI destination remain unchanged. [IQ-02 report](../IQ_02_INFRASTRUCTURE_QUALIFICATION_REPORT.md)
