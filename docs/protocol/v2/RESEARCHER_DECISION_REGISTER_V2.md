# Researcher decision register

AUTH-01–AUTH-16 remain recorded in the [historical register](../../validation/RESEARCHER_DECISION_REGISTER.md). AUTH-17–AUTH-28 originate from the researcher's SPR-02 master prompt, section 3. These decisions authorize the scoped work and leave scientific sign-off pending.

| Authorization and decision | Scope and limitation |
| --- | --- |
| AUTH-17 / D01 | Close IQ-02 for the qualified technical profile only |
| AUTH-18 / D02 | Adopt Ubuntu WSL2 on ext4 within demonstrated limits |
| AUTH-19 / D03 | Draft Scientific Protocol Revision 2.0 for review |
| AUTH-20 / D04 | Declare the AETHON extension subject to methodological validation |
| AUTH-21 / D05 | Retain the current title verbatim |
| AUTH-22 / D06 | Retain JAAI conditionally without contact, submission or financial terms |
| AUTH-23 / D07 | Revise objectives, questions, hypotheses and candidate contributions |
| AUTH-24 / D08 | Revise experimental design, estimands and statistical plan |
| AUTH-25 / D09 | Revise eligibility, provenance and reuse rules without acquisition |
| AUTH-26 / D10 | Reassess AC-26 while preserving historical FAIL and requiring later approval |
| AUTH-27 / D11 | Publish documentary changes on private develop through commits, push and CI |
| AUTH-28 / D12 | Keep Phase 02, acquisition, model training and definitive benchmarking blocked |

Every decision below requires explicit researcher approval. Supporting documents provide the rationale and evidence. Approval of the draft is separate from authorization to collect data, conduct the pilot or proceed to Phase 02.

| ID and decision | Alternatives | Recommendation | Evidence | Consequence or uncertainty |
| --- | --- | --- | --- | --- |
| R2-D01 Extension validation | Reject, retain independence, or accept conditional extension | Conditional empirical extension | [Basis](SCIENTIFIC_EXTENSION_JUSTIFICATION.md) | Requires original evidence and signed overlap assessment |
| R2-D02 Claims boundary | Separate or narrow individual claims | Sign the claim-by-claim boundary | [Basis](SCIENTIFIC_CLAIMS_BOUNDARY_V2.md) | Publication inventory and authorship remain open |
| R2-D03 Research questions | Use one primary or promote multiple endpoints | Adopt RQ1 and four exploratory questions | [Basis](RESEARCH_QUESTIONS_AND_HYPOTHESES_V2.md) | Preserves one confirmatory family |
| R2-D04 Hypothesis | Directional capacity or single-rate deadline endpoint | Use directional capacity if pilot supports identification | [Basis](STATISTICAL_ANALYSIS_PLAN_V2.md) | Practical effect and pilot needed |
| R2-D05 Primary estimand | Discrete capacity or modeled continuous threshold | Use equal-weight finite-grid contrast | [Basis](OPERATIONAL_ESTIMANDS_AND_METRICS.md) | Grid spacing and censoring govern precision |
| R2-D06 Detector population | One pipeline or wider panel | Freeze logistic regression and linear SVM | [Basis](EXPERIMENTAL_DESIGN_V2.md) | Inference applies to fixed panel |
| R2-D07 Resource accounting | Separate or shared quota | Separate generator and serving in sibling units | [Basis](WORKLOAD_AND_RESOURCE_ACCOUNTING_SPECIFICATION.md) | Complementary qualification required |
| R2-D08 Workloads | Periodic, Poisson or modulated | Use Poisson versus equilibrium modulated Poisson | [Basis](WORKLOAD_AND_RESOURCE_ACCOUNTING_SPECIFICATION.md) | Burst parameters and driver tolerance provisional |
| R2-D09 CPU and memory | Historical limits or alternative budget | Start with 2 CPU-seconds/s and 512 MiB | [Basis](EXPERIMENTAL_DESIGN_V2.md) | Synthetic scope only |
| R2-D10 Deadline and terminal ceilings | Adopt or revise candidate SLO | Review 10 ms and 5% then freeze other limits | [Basis](EXPERIMENTAL_DESIGN_V2.md) | Deployment and queue rationale needed |
| R2-D11 FPR ceiling | 1%, 0.5% or 0.1% | Prefer 1% candidate if tolerable | [Basis](SAMPLE_SIZE_AND_PRECISION_PLAN_V2.md) | Group precision unresolved |
| R2-D12 Recall margin | 2 pp, tighter or alternative metric | Consider 2 pp after security and precision review | [Basis](SAMPLE_SIZE_AND_PRECISION_PLAN_V2.md) | Discordance unknown |
| R2-D13 Eligibility | Strict independent test or descriptive-only cohorts | Require verified lineage and sufficient independent groups | [Basis](DATASET_GOVERNANCE_AND_REUSE_POLICY.md) | No eligible primary evidence yet |
| R2-D14 Reuse | Exclude all or permit disclosed role-limited reuse | Permit rights-verified training/development only for primary study | [Basis](DATASET_GOVERNANCE_AND_REUSE_POLICY.md) | Test overlap excludes independence claims |
| R2-D15 Lineage audit | Defer or authorize bounded custodian audit | Request future bounded audit once sources are defined | [Basis](DATASET_LINEAGE_MANIFEST_SPECIFICATION.md) | Separate authorization and attestation |
| R2-D16 Statistical precision | Conservative bounds or validated cluster method | Freeze coverage, effect and interval targets after pilot | [Basis](STATISTICAL_ANALYSIS_PLAN_V2.md) | May require more groups and sessions |
| R2-D17 Replication | Fixed counts or pilot-driven complete blocks | Use paired complete blocks and independent pilot | [Basis](EXPERIMENTAL_DESIGN_V2.md) | Dependence and execution variance unresolved |
| R2-D18 Budget | Minimal, intermediate or expanded | Prioritize core grid and approve only after precision analysis | [Basis](EXPERIMENTAL_BUDGET_V2.md) | Real-service cost unknown |
| R2-D19 AC-26-R2 | Retain original applicability or version replacement | Preserve historical FAIL and propose R2 prospectively | [Basis](ACCEPTANCE_CRITERIA_V2.md) | Actual differentiation evidence pending |
| R2-D20 Final approval | Approve, revise or reject | Review all unresolved gates before any approval | [Basis](RESEARCH_PROTOCOL_V2.md) | AC-34 PENDING and Phase 02 needs separate authority |
