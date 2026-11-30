# Cgroups v2 active memory validation

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

The Windows host reported about 11.3 GiB free before the sequence. Guest available memory was about 14 GiB and checked above 2 GiB immediately before the over-limit control. Transient user units verified `memory.max=536870912`, `memory.swap.max=0` and `pids.max=16`. Readback of each ancestor showed no tighter finite memory or swap constraint in the observed chain. The probe refused unexpected starting membership or a baseline charge over 64 MiB. A single disposable child touched each 4 KiB page of each accepted chunk; only acknowledged chunks are reported as completed. No global settings changed.

| Condition | Requested / acknowledged touched MiB | Highest sampled current bytes | Final peak bytes | Event deltas max / oom / oom_kill | Child exit |
| --- | ---: | ---: | ---: | ---: | ---: |
| Below limit | 128 / 128 | 144,392,192 | 144,392,192 | 0 / 0 / 0 | 0 |
| Over limit | 544 / 496 | 531,308,544 | 536,870,912 | 18 / 1 / 1 | -9 |

The over-limit attempt caused one cgroup-local OOM kill. The collector survived and reaped the worker. All recorded `memory.swap.current` snapshots were zero. End-of-probe current bytes fell to 8,351,744 below limit and 9,404,416 above, and only the collector remained before service shutdown. Both units and cgroups disappeared. Guest available memory remained about 14 GiB after the probes. This qualifies enforcement in the tested pattern and kernel. It does not establish a universal zero-overshoot guarantee or exact physical resident occupancy. `memory.peak` includes cgroup-accounted charges rather than process RSS. [Accounting](PROCESS_TREE_MEMORY_ACCOUNTING.md) · [Kernel definition](https://docs.kernel.org/admin-guide/cgroup-v2.html)
