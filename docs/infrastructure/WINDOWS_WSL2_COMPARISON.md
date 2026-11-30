# Windows and WSL2 comparison

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

| Dimension | Windows observed | WSL2 observed or candidate |
| --- | --- | --- |
| CPU isolation | Job Object cycle-share throttling observed; two-core equivalence unresolved | Unified cpu controller visible and delegated to user manager; enforcement not established by mount visibility |
| CPU placement | Host topology with asymmetric cores and SMT pairs; native affinity verified | Guest exposes a virtual topology; delegated cpuset unavailable to this user manager |
| Memory | Job commit cap rejected an over-cap allocation; peak commit semantics unresolved; per-process working set observed | memory controller and counters available; cgroup accounting includes file/cache/kernel charges and differs from commit and peak RSS |
| Process tree | Job Objects and per-worker accounting exercised | Group accounting available in ambient hierarchy; workload containment requires a delegated unit and verification |
| Timing | QPC metadata and synthetic instrument tested in Phase 01.4 | CLOCK_MONOTONIC metadata available; instrument has not run in the guest |
| Filesystem | Existing Windows-native workspace and baseline | /mnt/c uses 9p and Linux root uses ext4. Overhead is expected to differ; no controlled I/O benchmark was run |
| Security and operational complexity | Native environment and existing CI | Additional VM/runtime and delegation layer. WSL interoperability means Windows paths remain accessible unless controlled |
| Reproducibility | CPython 3.12.13 and installed requirements | Separate approved Linux-native Python 3.12 environment and recorded platform-specific pins required |

Prefer /mnt/c read-only for code inspection, and a dedicated ext4 workspace for future execution, subject to approval of the export or clone. Track a single source commit across both workspaces. Keep the Windows repository authoritative until a review decides otherwise. Linux-native storage avoids crossing the 9p boundary for imports and metadata, consistent with official guidance. No measured platform superiority is asserted. Compare OS, VM topology, filesystem location and instrumentation separately; do not pool results across platforms. [Microsoft filesystem guidance](https://learn.microsoft.com/en-us/windows/wsl/filesystems) · [Windows isolation evidence](../validation/RESOURCE_ISOLATION_VALIDATION.md)
