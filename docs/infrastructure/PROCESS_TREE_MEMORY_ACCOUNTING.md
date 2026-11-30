# Process-tree memory accounting

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

Read `cgroup.procs` for membership, `VmRSS` and `VmHWM` from /proc/PID/status, and Pss from /proc/PID/smaps_rollup. The probe takes a snapshot after each acknowledged allocation and attempts 50 ms periodic sampling while waiting for acknowledgement. The representative row is selected by largest observed `memory.current`, not independently by each process metric. Missing per-process values produce an unavailable aggregate instead of zero. Only the owned cgroup is read for these workload measurements.

| Representative sample | Processes | Cgroup current MiB | Sum RSS MiB | Sum PSS MiB |
| --- | ---: | ---: | ---: | ---: |
| Below-limit control | 2 | 137.70 | 155.65 | 143.77 |
| Over-limit control, before local OOM | 2 | 506.70 | 523.59 | 511.81 |

At those two sampling points, `memory.stat` anonymous/page-cache/kernel bytes were 143,675,392/0/602,112 and 529,661,952/0/1,359,872, respectively. These are accounting classes with asynchronous updates; detailed fields can overlap a kernel total and are not forced to sum exactly to current bytes. RSS sums can count shared pages repeatedly. PSS distributes shared pages proportionally and still samples only the measured processes. Sequential sampling can miss short-lived processes and transient peaks. Per-process high-water marks can happen at different times and cannot be added into a simultaneous tree peak. Linux counters here concern memory charged to a cgroup and resident mappings, which differ from Windows committed virtual memory and working-set measurements. [Memory controls](CGROUPS_V2_ACTIVE_MEMORY_VALIDATION.md)
