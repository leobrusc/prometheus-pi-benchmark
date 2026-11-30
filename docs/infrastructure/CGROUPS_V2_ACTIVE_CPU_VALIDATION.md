# Cgroups v2 active CPU validation

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Criteria frozen before execution

Run five fresh control/treatment pairs, reversing order every second pair. Use four bounded busy workers, one second before the common start, one second of warm-up, a 30-second steady measurement window, and bounded cleanup. Each unit has a 45-second watchdog, 16 tasks, a 512 MiB memory bound and zero group swap. Control uses no added CPU quota; treatment requests `cpu.max=200000 100000`. Confirm parent limits and group identity before work.

The treated criterion is 1.90–2.10 CPU-seconds per elapsed second in each repetition, with nonzero throttled periods and properly contained workers. Controls must exceed 2.10 CPU-seconds/s in each pair to establish demand. The ±5% engineering tolerance accommodates period alignment and short scheduling perturbations across a fixed 30-second window spanning about 300 periods. It does not imply dedicated physical cores. Report all repetitions, cgroup counter deltas, CPU pressure availability and cleanup status. Synthetic results do not change scientific resource budgets.

## Companion tests

Run two disposable memory controls, with 128 MiB acknowledged below the limit and bounded cumulative requested touched pages of at most 544 MiB above it. The upper allocation requires observed local OOM/rejection or another directly attributable limit event. Verify zero group swap, readable accounting and group cleanup.

Run at most eight local synthetic service sessions: three fresh stationary/bursty pairs at 180/s and two low-cost stationary controls at 180/s and 540/s. Each uses a two-second measurement window, 10 ms deadline as a fixed instrumentation threshold, the existing warm-up and drain, and 512 MiB memory, zero swap and two CPU-seconds/s for the transitively contained driver and service. Seeds are 411, 413 and 417 for the pairs, and 360 and 361 for the controls. The main fixed work count is 1500 and controls use one repeat. Include all arrivals, test monotonic intervals, and verify the unit exits. Stop on missing bounds, unrelated group members, failed unit cleanup or host memory pressure. The driver shares the Linux quota; comparison to Phase 01.4 must retain this difference.

## Observed results

The first setup attempt stopped before starting workers because cpu.max was absent in the unweighted control. A no-load readback verified that the default-weight property CPUWeight=100 activates the already delegated controller for these units. Applied that same default weight to both conditions and repeated the frozen sequence. This did not change either quota target or any acceptance threshold.

| Pair | Control elapsed s | Control CPU s/s | Capped elapsed s | Capped CPU s/s | Capped throttled/total periods | Capped throttled time s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 30.001205 | 3.999606 | 30.000358 | 1.999930 | 300/300 | 59.978184 |
| 2 | 30.000731 | 4.000307 | 30.000377 | 1.999935 | 300/300 | 59.977245 |
| 3 | 30.000878 | 3.999775 | 30.000641 | 1.999909 | 300/300 | 59.978270 |
| 4 | 30.000616 | 3.999804 | 30.000425 | 1.999844 | 300/300 | 59.980614 |
| 5 | 30.000434 | 3.999454 | 30.000520 | 1.999834 | 300/300 | 59.980062 |

Every capped unit read `200000 100000`, each control read `max 100000`, and ancestors in the inspected chain had no tighter finite CPU quota. Effective capacity is the difference in group usage_usec divided by elapsed monotonic seconds, expressed in CPU-seconds per second. All 5 capped runs are inside the frozen 1.90–2.10 range; all controls demonstrate saturation demand. The capped CPU pressure counters advanced materially during each treatment. Throttled duration can accumulate across concurrent tasks and is not a wall-time fraction. Each measurement observed exactly four busy children plus the collector. After reap only the collector remained, and after the transient unit stopped its cgroup disappeared. Guest affinity covered 14 logical CPUs with no delegated cpuset restriction. WSL's virtual topology does not certify placement on two physical cores.

The active sequence used `systemd-run --user --wait --pipe --collect --quiet` with `CPUWeight=100`, `RuntimeMaxSec=45s`, `TimeoutStopSec=3s`, `MemoryMax=512M`, `MemorySwapMax=0`, `TasksMax=16` and `OOMPolicy=continue`. Treatment alone added `CPUQuota=200%` and `CPUQuotaPeriodSec=100ms`. The command was bounded by an outer 55 s timeout. The unit command was the Linux venv's Python module `prometheus_pi.profiling.linux_cgroups_probe` with `cpu`, `memory-below`, `memory-over` or `service`. Use the manifest and fixed pretest order to reproduce. [Manifest](EXPERIMENTAL_ENVIRONMENT_MANIFEST.md)
