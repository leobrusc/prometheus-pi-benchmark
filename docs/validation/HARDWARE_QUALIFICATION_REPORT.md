# Hardware qualification report

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Observed inventory

| Item | Observed result |
| --- | --- |
| Processor | Intel Core Ultra 7 265U, AMD64/x64, 12 physical cores, 14 logical CPUs, all 14 in the inspecting process affinity mask |
| Memory | 33,777,467,392 bytes reported by Windows (31.46 GiB), about 12.47 GiB available during instrumentation inventory |
| OS and power | Windows 11 Pro, 10.0.26300, CPQD Power scheme unchanged |
| Virtualization | WMI reports a present hypervisor but false firmware, monitor extension and address translation flags. Nested virtualization and permission to run a VM remain unverified |
| Background | Three one-second system-wide busy snapshots were 4.4%, 2.1% and 6.0%; no sustained isolation demonstrated |
| Runtime | Existing CPython 3.12.13; common thread override variables unset; NumPy and SciPy each reported OpenBLAS initialized with 14 threads |
| Clocks | perf_counter backed by QueryPerformanceCounter, 100 ns reported resolution; monotonic implementation GetTickCount64 reported 15.625 ms |
| Mechanisms | Job Object APIs exported and probes below verified CPU throttling and job commit limits. Affinity is CPU placement, not a CPU time budget |

## Local pilot observations

The ephemeral Python harness used real monotonic dispatch and a simulated one-worker service with fixed 4 ms service and maximum four outstanding admitted items (including the item in service). Queue wait and completion were simulated from timestamps, without interprocess transport. Each primary replay had a 250 ms pre-roll. Two separate replay checks exercised actual synthetic warm-up, then reset simulation state for the measurement cohort. No integrity changes or privileged host reconfiguration were applied.

| Check | Observation | Disposition |
| --- | --- | --- |
| Clock | 20,000 reads, zero backwards, 3,965 duplicate ticks, 100 ns minimum positive increment | Pass for local counter behavior |
| Generator only | 50/250/500 requests/s yielded active-span rates 50.10/250.09/500.19. p95 dispatch delay at most 0.001 ms and p99 at most 0.022 ms | Pass against 1/2 ms pilot gates for locality and duration tested; busy-spin cost and contention with a real server remain open |
| Paired arrivals | Three seed-paired blocks, alternating order, four-second cohorts, 600 arrivals per replay. All-arrival conservation held for 3,600 requests; queue waits nonnegative | Pass for simulated accounting |
| Failure paths | Stationary cohort totals across blocks: 1,530 timely, 206 late, 49 queue timeouts, 15 rejections. Bursty: 654 timely, 566 late, 424 queue timeouts, 156 rejections | Measured harness behavior only; no scientific detector or capacity estimate |
| Scheduler and queue | Service-replay p95 dispatch delay 0.001 ms across six replays; stationary queue P95 8.269–9.374 ms, bursty 11.485–11.594 ms | Demonstrated semantic separation of scheduling and simulated queueing |
| Warm-up and repetition | Two separate 300-arrival warm-up replays each counted 272 timely; reset and replay of a fixed 600-arrival schedule yielded 524 and 525 timely. Queue P95 8.569 ms in both; dispatch P99 0.026 and 0.008 ms | Cohort segregation and repeated replay observed; no model initialization or independently restarted server tested |
| CPU | Job rate readback 100/10,000 (1%), single busy worker fell from 0.9922 to 0.1245 CPU-seconds per elapsed second | Effective local child-job throttling verified for the control; two equivalent cores and core placement remain unqualified |
| Memory | Job cap readback 96 MiB and 512 MiB. Both accepted a touched 24 MiB allocation and rejected planned 128 and 520 MiB additions, respectively | Commit enforcement verified for disposable child processes |
| Resident accounting | At 512 MiB cap, sampled RSS increased from 21,696,512 to 46,870,528 bytes after touching pages; private usage rose from 12,414,976 to 37,634,048 bytes | RSS represents resident working set; snapshots do not establish peak RSS. Job cap constrains commit rather than resident memory |

The pilot deliberately used sensitive synthetic settings to exercise failure paths. Reference proposal remains CPU batch 1, 512 MiB committed-memory cap with RSS reported separately, deadline 10 ms and maximum deadline misses 5%. Evaluate a 50 ms sensitivity before pre-registration. Validate isolated driver/service and telemetry under the target pipeline before a formal capacity study, with fixed thread caps verified at runtime. [Protocol](INFRASTRUCTURE_PILOT_PROTOCOL.md) · [Microsoft CPU rate control](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_cpu_rate_control_information) · [Microsoft memory limits](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information)
