# Contribution differentiation matrix

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

| Proposed claim | Established overlap | Differentiation demonstrated at design level | Open condition |
| --- | --- | --- | --- |
| Compare sparse and contextual detection | Akinrele and Gowda | Same comparison under prespecified CPU workloads and injection-specific labels | Source eligibility and compute caps |
| Measure latency–quality trade-offs | BERM and community benchmarks | Standalone batch-one P95 plus RSS and bytes, separating marginal classifier from pipeline cost | Reference host and independent sessions |
| Evaluate rare false alarms | PromptShield and PIGuard | Independent group-aware verification and measured precision at frozen cutoffs | Eligible independent benign groups |
| Select deployment candidates | BERM frontier and PromptShield FPR regimes | Joint uncertainty and explicit feasible/infeasible/indeterminate decisions | Predeclared joint family and validated intervals |
| Characterize transfer | Akinrele and Gowda, BERM | Uniform lineage-aware grouping and transfer procedure across matched candidates | Revision-level provenance; pretraining exposure remains uncertain |

The documented differences concern the tested decision setting and estimands. Universal priority and algorithmic novelty remain unestablished. [Evidence table](CLOSEST_RELATED_WORKS_COMPARISON.md)
