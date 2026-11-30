# Multiobjective analysis protocol

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Represent each deployable configuration by (−recall, FPR, P95 end-to-end milliseconds, peak RSS MiB) on common ID data and workload. Minimize every coordinate. Candidate A dominates B if every coordinate of A is no larger and at least one is strictly smaller. The empirical front is the set of nondominated configurations. Report throughput and bytes separately and test alternate fronts with them. Compare alternate prevalence mixes, latency quantiles and precision tolerances. Avoid combining endpoints into an arbitrary score.

Resample detector groups jointly across models and preserve matched profiler blocks in an independent workload resample when design supports independence. Recompute objective vectors and Pareto membership per draw; report membership frequency as stability, with uncertainty and workload scope. For RQ6 define interactive CPU and memory-constrained batch scenarios before unsealing, each with minimum recall and maximum FPR, latency and RSS; batch scenarios also specify minimum throughput. Set budgets with the researcher from operational workload requirements. A configuration is feasible when conservative simultaneous one-sided bounds clear all limits, infeasible when a bound demonstrates violation, and indeterminate otherwise. Use Bonferroni adjustment across declared configurations and constraints with explicit denominator. [Profiling](COMPUTATIONAL_PROFILING_PROTOCOL.md)

## Phase 01.1 refinement
Use the expanded directional coverage family, conditional resampling interpretation and INDETERMINATE criteria in the [uncertainty-aware protocol](validation/UNCERTAINTY_AWARE_PARETO_PROTOCOL.md).
