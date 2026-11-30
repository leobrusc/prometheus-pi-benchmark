# Research traceability matrix

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

| Gap | Question | Hypothesis | Design and dataset | Models | Metric | Procedure | Expected evidence and contribution |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G1 | RQ1 | H1 | Locked grouped ID corpus | Sparse vs fine-tuned champions | Recall + realized FPR | Paired group bootstrap | Magnitude and uncertainty of quality difference |
| G1 | RQ2 | Exploratory | Fixed workload on CPU | All eligible pipelines | P95, throughput, RSS, bytes | Matched profiler block intervals | Measured operational resource trade-offs |
| G3 | RQ3 | Exploratory | Common ID and profiling workload | All eligible pipelines | −Recall, FPR, P95, RSS | Joint resampling and dominance | Stable and uncertain front membership |
| G2 | RQ4 | Exploratory | Static reviewed clean/variant pairs | All eligible pipelines | Paired recall and FPR changes | Parent/provenance group bootstrap | Conditional robustness characterization |
| G2 | RQ5 | Exploratory | Deduplicated domain holds and NotInject | Locked procedure by holdout | Recall, FPR, AP where defined | Group intervals by fixed domain | Transfer limits by source and family |
| G3 | RQ6 | Exploratory | Scenario constraints on matched workloads | Eligible deployable pipelines | Recall, FPR, latency, RSS, optional throughput | Simultaneous one-sided limits | Conditional feasibility and indeterminacy |

[Gap analysis](RESEARCH_GAP_ANALYSIS.md) · [Design](EXPERIMENTAL_PROTOCOL.md) · [Statistics](STATISTICAL_ANALYSIS_PLAN.md)

## Phase 01.1 refinements
RQ1 keeps the paired recall contrast with independent benign FPR verification and a proposed 0.02 operational interpretation margin. RQ2 records full CPU pipeline and separate throughput. RQ3 reports joint resampling stability; RQ4 and RQ5 keep static pairs and lineage-aware holds. RQ6 uses simultaneous directional bounds and reports INDETERMINATE when the evidence is insufficient. [Rare-event analysis](validation/RARE_EVENT_STATISTICAL_ANALYSIS.md) · [Pareto protocol](validation/UNCERTAINTY_AWARE_PARETO_PROTOCOL.md)
