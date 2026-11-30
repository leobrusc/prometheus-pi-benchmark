# Operational constraints analysis

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Every value on this page is PROPOSED. Approval requires documented hardware, target population, eligibility and acceptable precision. See [deployment scenarios](DEPLOYMENT_SCENARIOS.md).

| Parameter | Interpretation and measurement | Feasibility, sample requirement and sensitivity | Recommendation |
| --- | --- | --- | --- |
| FPR 0.1%, 0.5%, 1% | Benign false alarms / eligible benign records, frozen policy | At 95%, zero-FP floors 2,995/598/299 independent negatives before adjustments; plan for nonzero FP and clustering | 1% primary candidate; 0.5% and 0.1% conditional sensitivity |
| Recall margin 0.02 | Two percentage points, paired difference among injection positives | Requires hundreds to thousands of positive pairs depending on discordance; elicit missed injections and compare 0.01 and 0.05 as sensitivity | 0.02 practical margin |
| CPU, batch 1 | Fixed thread settings, host and workload, one request per timed call | Candidate executability unknown pending pilot; batch and thread changes reported in separate strata | CPU with batch 1 primary |
| P95 5/10/50 ms | Warm wall time from accepted in-memory input through preprocessing, inference and decision; classifier-only begins at prepared features | Start with ten paired sessions and 1,000 requests each; require protocol precision, note thermal/load and input lengths | 10 and 50 ms scenario targets; 5 ms stress case |
| Memory 128/256/512 MiB | Total resident peak of monitored worker scope; idle resident snapshot and incremental peak minus baseline reported separately; private committed bytes are separate | Same reference host, workload and process scope; sampling can miss spikes; shared page accounting specified | 256 and 512 MiB targets; 128 MiB stress case |
| Serialized bytes 10/50/100 MiB | Exact deployment assets including preprocessing and tokenizer, measured uncompressed unless scenario explicitly defines a compressed package | One hash-verified manifest per candidate; repeat after build or quantization change; report runtime install separately | 50 and 100 MiB targets; 10 MiB stress case |
| α 0.05, confidence 0.95 | One two-sided recall contrast; use one-sided bounds for directional operational constraints | Family-wise allocation increases required observations; 90%/99% diagnostic sensitivity only | Keep 0.05/0.95 |
| 10,000 bootstrap draws | Joint paired/group and session resampling; draw count distinct from data size | Standard error of a 2.5% draw proportion ≈0.00156; check alternate seeds and increase draws for extreme adjusted tails | 10,000 exploratory default; increase for tail precision |
| Holm–Bonferroni | Step-down control for any future prespecified family of hypothesis tests | No adjustment for single H1; use simultaneous Bonferroni bounds for RQ6 decision labels | Keep explicit distinction |

Throughput is completed requests divided by elapsed wall time under a separate sustained workload with declared input lengths, concurrency, batch size, timeouts and failures. Do not infer throughput as the inverse of single-request P95. [Profiling protocol](../COMPUTATIONAL_PROFILING_PROTOCOL.md)
