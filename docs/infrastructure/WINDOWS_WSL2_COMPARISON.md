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

## IQ-02 measured comparison

WSL2 enforced the test CPU budget on a cgroup (1.999834–1.999935 CPU-s/s across five treated 30-second windows). The earlier Windows Job Object control measured 2.168–2.219 CPU-s/s and used cycle-share controls with native host affinity. These measurements use distinct units and topology. Linux also rejected excess touched pages through a local OOM, with a directly observed 512 MiB charged peak, whereas Windows rejected the allocation with peak commit telemetry exceeding its configured value after the failed charge. Cgroup current/peak, sum RSS, sum PSS, and Windows committed/working-set counters have distinct scopes.

Matching synthetic workload seeds and rates improve comparability, but the guest differs in virtual CPU topology, scheduler and runtime build. The Linux driver shared the service group; Windows excluded driver CPUs from the two placed service CPUs. Differences in end-to-end latency or timely fractions therefore remain descriptive. No measured ext4-versus-9p experiment was performed. Prefer user-scoped WSL2/ext4 for the qualified technical isolation profile and retain Windows baseline regression. Scientific resource and deadline decisions remain outside IQ-02. [Linux service](LINUX_REFERENCE_SERVICE_VALIDATION.md) · [CPU control](CGROUPS_V2_ACTIVE_CPU_VALIDATION.md)
