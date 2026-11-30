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
