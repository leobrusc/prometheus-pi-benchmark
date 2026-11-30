# Cgroups v2 active CPU validation

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Criteria frozen before execution

Run five fresh control/treatment pairs, reversing order every second pair. Use four bounded busy workers, one second before the common start, one second of warm-up, a 30-second steady measurement window, and bounded cleanup. Each unit has a 45-second watchdog, 16 tasks, a 512 MiB memory bound and zero group swap. Control uses no added CPU quota; treatment requests `cpu.max=200000 100000`. Confirm parent limits and group identity before work.

The treated criterion is 1.90–2.10 CPU-seconds per elapsed second in each repetition, with nonzero throttled periods and properly contained workers. Controls must exceed 2.10 CPU-seconds/s in each pair to establish demand. The ±5% engineering tolerance accommodates period alignment and short scheduling perturbations across a fixed 30-second window spanning about 300 periods. It does not imply dedicated physical cores. Report all repetitions, cgroup counter deltas, CPU pressure availability and cleanup status. Synthetic results do not change scientific resource budgets.

## Companion tests

Run two disposable memory controls, with 128 MiB acknowledged below the limit and bounded cumulative requested touched pages of at most 544 MiB above it. The upper allocation requires observed local OOM/rejection or another directly attributable limit event. Verify zero group swap, readable accounting and group cleanup.

Run at most eight local synthetic service sessions: three fresh stationary/bursty pairs at 180/s and two low-cost stationary controls at 180/s and 540/s. Each uses a two-second measurement window, 10 ms deadline as a fixed instrumentation threshold, the existing warm-up and drain, and 512 MiB memory, zero swap and two CPU-seconds/s for the transitively contained driver and service. Seeds are 411, 413 and 417 for the pairs, and 360 and 361 for the controls. The main fixed work count is 1500 and controls use one repeat. Include all arrivals, test monotonic intervals, and verify the unit exits. Stop on missing bounds, unrelated group members, failed unit cleanup or host memory pressure. The driver shares the Linux quota; comparison to Phase 01.4 must retain this difference.
