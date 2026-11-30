# Reference workload qualification

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Fixed qualification configuration

Eight fresh service processes ran sequentially in the corrected execution. A pair uses identical count, payload sequence and CPU-cost setting, with seed-paired stationary and burst traces. Both use a two-second measurement cohort at 180 offered requests/s and 360 intended arrivals. Stationary arrival times are conditionally uniform; the burst schedule redistributes the same count using 3× intensity for 0.5 seconds and one-third intensity for 1.5 seconds. Seeds 411, 413 and 417 use stationary-first, burst-first and stationary-first order. The payload sequence is generated with seed + 1000; synthetic text lengths are 64, 256 and 1,024 characters. Each session performs ten warm-up calls at 20 ms spacing, a 50 ms pause, one measurement window and 50 ms drain before orderly close. Candidate settings are batch 1, 10 ms deadline and 5% maximum deadline misses. No acceptance level was adjusted after observation.

## Corrected observations

| Seed | Offered/s | Profile | Work repeats | Offered | Admitted | Completed | Timely | Late | Timeout | Rejected | Arrival P95 ms | Queue P95 ms | Completed E2E P95 ms | Worker CPU s |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 360 | 180 | Stationary | 1 | 360 | 360 | 360 | 360 | 0 | 0 | 0 | 1.563 | 0.425 | 2.094 | 0.141 |
| 361 | 540 | Stationary | 1 | 1080 | 1074 | 1074 | 1074 | 0 | 0 | 6 | 3.123 | 0.66 | 3.709 | 0.203 |
| 411 | 180 | Stationary | 1500 | 360 | 358 | 339 | 290 | 49 | 21 | 0 | 4.987 | 7.753 | 12.213 | 1.047 |
| 411 | 180 | Bursty | 1500 | 360 | 333 | 223 | 121 | 102 | 121 | 16 | 9.215 | 10.254 | 13.989 | 0.813 |
| 413 | 180 | Bursty | 1500 | 360 | 349 | 243 | 141 | 102 | 111 | 6 | 8.523 | 10.074 | 14.267 | 0.797 |
| 413 | 180 | Stationary | 1500 | 360 | 358 | 347 | 297 | 50 | 13 | 0 | 5.467 | 6.954 | 12.137 | 1.094 |
| 417 | 180 | Stationary | 1500 | 360 | 360 | 346 | 306 | 40 | 14 | 0 | 4.991 | 6.775 | 11.831 | 1.250 |
| 417 | 180 | Bursty | 1500 | 360 | 333 | 219 | 107 | 112 | 124 | 17 | 9.006 | 10.148 | 14.184 | 0.766 |

All 3,600 intended arrivals across the corrected sessions received one disposition. There were zero driver staging overflows and no missing replies. In the paired measurement, stationary yielded 893 timely of 1,080 arrivals (82.69%) and bursty yielded 369 of 1,080 (34.17%). Aggregate timely rates were 148.83/s and 61.50/s, conditional on the synthetic service. Pairwise increases in deadline miss fraction ranged from 43.33 to 55.28 percentage points. Both profiles exceeded the candidate 5% deadline-miss ceiling at this rate. Two-second samples and three pairs do not identify sustainable capacity, a real-service effect or a stable queue boundary.

The low-cost pipe-path controls yielded 360/360 timely at 180/s and 1,074/1,080 timely at 540/s. Driver dispatch P95 was at most 0.002 ms over all runs. At 540/s the low-cost control rejected six arrivals despite that dispatch timing. Arrival delay includes writer and service receive scheduling. Under bursty high-cost work, arrival P95 reached 9.235 ms, so separation of generator overhead, pipe backpressure and service operation remains incomplete at peak pressure. Background CPU busy snapshot was 7.2% before the corrected sequence. [Instrumentation semantics](END_TO_END_INSTRUMENTATION_REPORT.md) · [Isolation](RESOURCE_ISOLATION_VALIDATION.md)

## Reproduction recipe

Use the repository virtual environment on the documented host. In the driver, exclude service-affinity CPUs and call run_session with one fresh ReferenceJob(cpu_rate=1429, memory_bytes=536870912) per row, worker_cores=[2, 3], seconds=2 and deadline_ms=10. Use each table seed, offered rate, workload profile and work repeat count. Compute empirical nearest-rank P95 from the timestamp differences and retain the denominator of intended requests. Revalidate CPU topology before reusing these placement IDs on another host.
