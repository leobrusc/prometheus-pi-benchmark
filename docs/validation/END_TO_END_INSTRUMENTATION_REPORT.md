# End-to-end instrumentation report

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Event contract

| Field | Timestamp or meaning |
| --- | --- |
| scheduled_ns | Intended arrival from the frozen, open-loop trace |
| dispatch_ns | Driver enqueues frame on bounded transport staging queue |
| pipe_write_start_ns | Dedicated writer starts transfer |
| arrival_ns | Service reads complete frame; measured before validation |
| admission_ns, queue_entry_ns | Successful bounded queue offer; null when rejected |
| processing_start_ns, processing_completion_ns | Worker starts and finishes the synthetic operation; expired or failed work can lack completion |
| response_send_ns, response_completion_ns | Server emits result and driver receives a complete reply |
| timeout_ns | Scheduled deadline for timeouts, late completions and missing replies; it is a deadline timestamp, not a separate timer observation |
| rejection_reason, service_outcome, outcome | Queue/input reason, service disposition and terminal all-arrival classification |

Times use one Windows monotonic performance counter across processes. The driver uses precomputed intended times and does not wait for responses before scheduling later arrivals. A bounded outbound queue prevents unbounded staging. Driver queue overflow and missing replies are retained. A complete response after its deadline remains late. Event records preserve nulls for unobserved transitions.

Offered rate uses intended arrivals per measurement second. Admitted rate counts admitted requests. Completed throughput counts valid worker completions from the cohort, including late ones. Successful throughput counts completed decisions received by the driver irrespective of deadline. Deadline-compliant throughput counts timely valid replies. Use scheduled-to-receipt for end-to-end latency and report completion-conditioned quantiles separately from the all-arrival miss fraction. Worker timing excludes transport and queue wait. Admission and queue entry share a stamp immediately before the successful queue offer.

Verification uses the isolated process integration test for IDs, timestamps and conservation, plus unit tests for invalid input, queue overflow, expired arrivals, queue expiration, worker memory failure and missing acknowledgments. Warm-up and drain are excluded from the scheduled measurement cohort while late completions remain attributable to their original cohort. The two-second qualification runs do not establish steady-state stability. Pipe receipt includes writer scheduling and parser wait; a low driver dispatch delay alone cannot establish headroom. [Observed workload](REFERENCE_WORKLOAD_QUALIFICATION.md)
