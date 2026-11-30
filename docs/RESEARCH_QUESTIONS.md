# Research questions

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

The unit for detector inference is a provenance group. Every system receives paired evaluation inputs. The principal confirmatory comparison is between one development-selected sparse champion and one development-selected compact fine-tuned champion.

| ID | Question and motivation | Predictors and outcomes | Controls and confounds | Analysis and interpretation |
| --- | --- | --- | --- | --- |
| RQ1 | How do sparse and compact fine-tuned detectors compare in recall at a deployment-relevant operating point (G1, PromptShield)? | Classifier pipeline; locked-threshold recall and realized FPR | Common split and threshold policy; class prevalence, training and pretraining histories | Paired cluster bootstrap, H1. Interpret jointly with FPR and practical margin |
| RQ2 | What CPU costs arise under a matched workload (G1, BERM)? | Pipeline, execution mode and batch; P95 end-to-end latency, throughput, peak RSS, bytes | Matched host, thread cap and inputs; length, cache, scheduler and backend | Paired profiling blocks, descriptive uncertainty; all claims conditional on workload |
| RQ3 | What quality and cost trade-offs are supported by the data (G3)? | Configuration; recall, FPR, latency and RAM | Common workload and metric definitions; measurement error and correlated objectives | Pareto membership and resampling stability, exploratory |
| RQ4 | How stable are fixed detectors across approved static text conditions (G2, InjecGuard)? | Clean versus paired variant, severity and family; recall/FPR changes | Blinded label reconciliation and frozen threshold; changed meaning, length, sampling | Paired source-group intervals and eligible coverage; exploratory |
| RQ5 | How well do locked procedures transfer across source, family and language shifts (G2, PMLR and Fomin)? | Held-out domain type; recall, FPR, AP | Remove shared groups and freeze data mapping; label policy, prevalence, unknown pretraining | Domain-specific estimates and conditional uncertainty; exploratory |
| RQ6 | Which configurations meet CPU and detection budgets (G3, PromptShield)? | Scenario, pipeline and workload; security and resource bounds | Same profile and lock; target workload realism | Simultaneous feasibility bounds; feasible, infeasible or indeterminate |

See [hypotheses](HYPOTHESES.md) and [traceability](RESEARCH_TRACEABILITY_MATRIX.md).

## Phase 01.1 reassessment
All six questions remain justified. RQ1 retains a single preregistered contrast conditional on positive design adequacy. RQ2 separates standalone CPU cost and throughput. RQ3 estimates conditional front stability. RQ4 remains offline and static. RQ5 retains source/family/language comparisons. RQ6 requires supported constraint bounds and permits indeterminate outcomes. [Operational proposal](validation/OPERATIONAL_CONSTRAINTS_ANALYSIS.md)
