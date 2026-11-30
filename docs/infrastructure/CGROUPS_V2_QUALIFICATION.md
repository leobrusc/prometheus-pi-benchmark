# Cgroups v2 qualification

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Observed hierarchy and permissions

The guest mounts cgroup2 with rw,nosuid,nodev,noexec,relatime,nsdelegate. Root cgroup.controllers and cgroup.subtree_control include cpu, cpuset, memory, pids and io. The normal diagnostic command ran in /init.scope. It could read cpu.max (max 100000), cpu.stat and cpu.pressure, cpuset.cpus.effective (0-13), memory.max and memory.swap.max (both max), current/peak memory, memory.stat, memory.events, memory.swap.current, pids.max and io.stat. Root and /init.scope controls were nonwritable. These counters are ambient snapshots, with no experimental workload or formal baseline.

The user manager showed Delegate=yes and DelegateControllers=cpu memory pids. Its subtree_control contained those three controllers and was writable for the inspecting user, as was cgroup.procs. The current user manager does not expose cpuset or io as delegated controllers. These Linux diagnostics verify control visibility and likely user-scope usability. They do not demonstrate enforcement. [Kernel controller semantics](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [systemd delegation](https://systemd.io/CGROUP_DELEGATION/)

## Proposed isolated validation

Candidate per-unit budgets are cpu.max 200000 100000, memory.max 536870912 and memory.swap.max 0, with a bounded process count and duration. User service proposal uses systemd-run --user with CPUQuota=200%, CPUQuotaPeriodSec=100ms, MemoryMax=512M, MemorySwapMax=0, TasksMax=16 and RuntimeMaxSec=30s. Record actual values and ancestor constraints after creation. Avoid changes to the hierarchy root and global systemd policy.

Run four disposable workers under an identical wall-clock window, read cpu.stat deltas before and after, and compare the throttled rate with 2 CPU-seconds per wall second. A preliminary tolerance of ±10% over stable windows of at least five seconds is proposed for technical screening, with repetition and an uncapped reference required to assess load and scheduler sensitivity. Record throttling and pressure and separately report guest affinity and host topology. Independently run a stepped touched allocation in a single short-lived child with an upper test bound, record memory.current, memory.peak, memory.stat, memory.events and swap counters, then reap the unit. Keep an external watchdog and never increase memory pressure if unrelated processes appear in the target unit. Expected workload termination remains scoped to the disposable group.

Cgroup memory includes anonymous, file-backed and applicable kernel charges; group peak is not peak per-process RSS. CPU quota measures CPU time bandwidth, not physical placement or performance. Swap for this process group is separate from VM swap. Active validation is permission-gated. [Windows comparison](WINDOWS_WSL2_COMPARISON.md)
