# Infrastructure pilot protocol

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Authorization and scope

The researcher explicitly authorized a local synthetic pilot, including caps on pilot child processes. Use only simulated service and fixed generated schedules. Use the existing Python environment and an ephemeral script, with no system settings changed. No real inputs, classifier fitting, or deployment benchmark.

## Qualification rules

1. Read 20,000 successive high-resolution counter values. Require no backwards steps; report duplicate ticks and minimum positive increment. Use perf_counter_ns rather than the coarser monotonic implementation observed on this host.
2. Generate equal-count traces for stationary and bursty profiles. Replay three disjoint paired blocks with alternating order, a short separate warm-up, and explicit scheduled/dispatch/enqueue/service/reply timestamps. Report intended rate, observed arrival rate and p95 dispatch lag in simulation. Count a scheduled item once across timely, late, rejected or timed out. Deliberately exercise bounded-queue rejection and timeout. Check nonnegative queue wait and request conservation.
3. Run generator-only diagnostics across increasing rates. Report p95 and p99 dispatch lag. Accept a candidate rate for further timing only if generator-only p95 is at most 1 ms and p99 at most 2 ms, and the service replay itself does not show an equivalent driver bottleneck. These pilot limits concern a 10 ms candidate deadline and apply only to the local timer and synthetic service.
4. Query working-set and private memory before and after an explicitly touched allocation in a disposable process. Measure a bounded Job Object commit limit with a below-cap and planned over-cap allocation. For CPU cap, compare worker CPU-seconds per elapsed second under uncapped and capped jobs with the same single busy-worker workload. Verify applied settings by API success and observed throttling. Mark unavailable or ambiguous mechanisms as such. A deliberately small control cap checks mechanism behavior only. The candidate 512 MiB job commit cap is also probed independently if supported; neither control validates a two-core reference allocation.
5. Report warm-up separately, block-to-block variation, generator sensitivity and the mechanism-specific isolation evidence. A successful synthetic probe cannot qualify capacity or security. [Hardware results](HARDWARE_QUALIFICATION_REPORT.md)
