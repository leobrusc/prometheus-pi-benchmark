# Workload design specification

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Proposed research questions and experimental phases

OQ1 estimates the change in deadline miss probability under a bursty versus stationary arrival process at the same mean offered rate. OQ2 estimates the supported rate region over resource tiers. OQ3 characterizes queueing, tail latency, memory failures and goodput as load rises. OQ1 is the proposed sole confirmatory operational contrast. OQ2–OQ3 are exploratory, with simultaneous uncertainty for any reported feasibility decisions. Earlier classifier comparisons become supporting descriptive security characterization subject to researcher approval.

Use a local standalone CPU detector with a fixed tokenizer, execution backend, precision, decision policy, bounded queue, request deadline and batch size 1. Use independent open-loop arrivals. Generate stationary Poisson arrivals and a prespecified two-state burst schedule with matched mean offered rate, same duration and same payload mix. Freeze burst duration, peak-to-mean ratio and whether the claim targets a deterministic mix or a population of traces. Closed-loop fixed-client tests are diagnostic and report achieved rate; never label them equivalent to open-loop throughput.

| Candidate axis | Proposed use |
| --- | --- |
| CPU 1, 2, 4, 8 core-equivalents | Use 2 as reference, 1 and 4 as scaling checks, and 8 only with defensible topology/isolation |
| Memory 128, 256, 512, 1024 MiB | Reference 512; bracket 256/1024 when working set permits, 128 as stress check |
| Concurrency 1, 2, 4, 8, 16, 32 | Closed-loop diagnostic 1/4/16 first. Separately set fixed open-loop worker and in-flight limits using isolation checks; test intermediate and maximum settings only around observed knees |
| Offered rate 10, 50, 100, 250, 500 requests/s | Screen ascending stationary rates on each selected resource tier. Refine adjacent credible feasible/failing rates in the design stage only |
| Stationary, bursty and saturation | Bursty paired at a single prespecified mean rate for OQ1. Exploratory burst checks near transition; saturation identified by rate sweeps, backlog and goodput |

Use a three-stage allocation. First qualify generator overhead, service headroom, telemetry and resource enforcement with inert fixtures. Then screen a reference profile (2 core-equivalents, 512 MiB) and one-axis resource contrasts, using a fixed budget and independent development seeds. Before inference freeze one reference detector, quota, matched offered rate, workload distributions and complete confirmatory plan. Use fresh disjoint seeds and sessions for the frozen primary condition and separately for any inferential capacity grid. Select two representative fixed detector pipelines for exploratory effect heterogeneity if resource and provenance gates permit. Release all tested cells and reasons for omitted settings.

## Measurement

Record intended arrival, actual dispatch, admission, worker start, decision completion and response receipt under a shared monotonic clock. Service time is worker start to completed decision, inclusive of preprocessing, feature calculation and scoring. Queue time is admission to worker start. End-to-end time is scheduled arrival to response receipt, including dispatch lag and transport; decompose where timestamps permit. Report warm P50/P95/P99 among completed responses with explicit censoring/selection, and all-arrival deadline misses as primary. Expose guard-only scoring time separately. Track offered, accepted and completed rate, timely valid completions per scheduled second, queue length, deadline misses, drops, errors and late completions. Count every intended arrival once; retain timer-aligned cohort accounting during drain. Late responses cannot improve timely goodput.

Each session starts with a fresh process, fixed warm-up, then a frozen measurement interval and drain deadline. Pilot-proposed durations are 30 seconds warm-up and 120 seconds measurement; extend before freeze if thermal or backlog transients dominate. Randomize treatment order within matched independent sessions and repeat across distinct launch blocks with distinct trace seeds. Reserve capacity for the generator and verify driver lag; invalidate external harness faults under prespecified checks, while retaining service-side drops, timeouts, OOMs and overload. Report all failed and invalidated runs. [Statistics](OPERATIONAL_STATISTICAL_ANALYSIS_PLAN.md)
