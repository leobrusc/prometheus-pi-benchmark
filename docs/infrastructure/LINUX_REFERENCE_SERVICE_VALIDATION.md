# Linux reference service and instrumentation validation

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

The existing synthetic service and workload driver ran unmodified in eight fresh transient units using the Linux venv. The driver and service shared each unit's CPU and memory budget; the Windows Phase 01.4 affinity arrangement placed the driver outside service CPUs. Trace generation, terminal classification and the service's deterministic transform were reused. Each paired stationary/burst run used rate 180/s, a two-second cohort, 1500 repeat-cost units, ten warm-up calls and a bounded drain. Seeds, order and low-cost controls were frozen in the pretest plan. The 10 ms deadline was an instrumentation setting. No listening sockets were used.

| Seed | Offered/s | Profile | Scheduled | Arrived | Admitted | Completed | Timely | Late | Timeout | Rejected | Queue P95 ms | Service P95 ms | Completed E2E P95 ms | Group CPU s | Group peak bytes |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 360 | 180 | Stationary | 360 | 360 | 360 | 360 | 360 | 0 | 0 | 0 | 0.170 | 0.079 | 1.771 | 0.377 | 16207872 |
| 361 | 540 | Stationary | 1080 | 1080 | 1076 | 1076 | 1076 | 0 | 0 | 4 | 0.258 | 0.059 | 3.444 | 0.918 | 17780736 |
| 411 | 180 | Burst | 360 | 360 | 353 | 328 | 264 | 64 | 25 | 7 | 7.732 | 2.054 | 11.727 | 0.906 | 16207872 |
| 411 | 180 | Stationary | 360 | 360 | 360 | 360 | 353 | 7 | 0 | 0 | 3.141 | 1.875 | 6.206 | 0.902 | 16474112 |
| 413 | 180 | Burst | 360 | 360 | 350 | 324 | 265 | 59 | 31 | 5 | 8.005 | 2.524 | 12.146 | 0.930 | 16216064 |
| 413 | 180 | Stationary | 360 | 360 | 360 | 360 | 360 | 0 | 0 | 0 | 1.927 | 1.724 | 4.838 | 0.913 | 16211968 |
| 417 | 180 | Burst | 360 | 360 | 356 | 331 | 250 | 81 | 27 | 2 | 8.484 | 2.042 | 11.962 | 0.923 | 15945728 |
| 417 | 180 | Stationary | 360 | 360 | 360 | 360 | 360 | 0 | 0 | 0 | 2.552 | 1.702 | 4.729 | 0.886 | 16207872 |

All **3,600** intended arrivals had unique identifiers and a terminal outcome. All reached the service. Completed and successful counts were identical in these runs, including late valid decisions. Noncompletion was classified as timeout or rejection; no driver overflow, transport failure or missing reply occurred in this measurement. The automated suite exercises those accounting paths separately. Reconciliation used the original deadlines and scheduled arrival timestamps. Run-session telemetry records queue entry, service start and finish, and response completion; the probe verified nonnegative cross-process intervals before computing nearest-rank P95. Timeout timestamps encode the deadline and rejection reasons remain in the service ledger. Completed latency is conditional on observed completion.

For paired runs only, stationary was 1,073/1,080 timely (99.35%) and burst was 779/1,080 (72.13%). Timely throughput was 178.83 and 129.83/s, respectively, on a pooled same-profile six-second denominator. Bursty runs admitted 1,059 of 1,080 and completed 983; 204 were late, 83 timed out, and 14 were rejected. Low-cost 540/s returned four queue rejections, so that rate does not prove unrestricted instrumentation headroom. Driver dispatch P95 was at most 0.001707 ms; service arrival delay includes pipe and receive scheduling. No service session recorded CPU throttling. Worker RSS snapshots were 14,168,064–14,295,040 bytes; group peak charges were 15,945,728–17,780,736 bytes. These compare separate scopes and neither proves exclusive physical usage. Each unit was collected, and the source snapshot remained byte-identical.

Three short synthetic pairs at one main rate establish instrument functionality and controlled accounting. They cannot identify detector performance or steady-state service capacity, establish platform superiority or approve a scientific deadline. [Prior Windows results](../validation/REFERENCE_WORKLOAD_QUALIFICATION.md) · [Pretest plan](CGROUPS_V2_ACTIVE_CPU_VALIDATION.md)
