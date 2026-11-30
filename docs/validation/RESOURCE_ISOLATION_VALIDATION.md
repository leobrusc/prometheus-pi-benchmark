# Windows resource isolation validation

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Observed construction

GetLogicalProcessorInformationEx reported 12 physical cores, 14 logical processors and a single processor group. Logical pairs 0–1 and 10–11 were siblings in efficiency class 1. The service used logical CPUs 2 and 3 on separate class-0 physical cores, with the driver excluded from those cores. Affinity readback matched [2, 3] in all eight replays. One process and one worker served each replay. The synthetic operation uses the standard library and has no native inference thread pool. A future detector must requalify its library and runtime threads.

The Windows virtual-environment launcher initially produced zero CPU measurements for the parent redirector. Direct attachment to its redirected interpreter also returned WinError 5. The corrected instrument launches the same base CPython directly with site imports disabled and confirms the worker's PID, affinity and resource settings before sending work. The driver remains in the existing virtual environment. The preliminary round is superseded by the corrected measurements below.

## CPU cap and effective allocation

Job Object hard-cap readback was 1429/10000 (14.29% cycle share). The candidate setting derives nominally from two of 14 logical CPUs; class heterogeneity and scheduling mean cycle share cannot be equated to CPU time directly. A four-process CPU-busy control used distinct, read-back class-0 CPU affinities on processors 2, 3, 4 and 5. Over three balanced four-second pairs, summed CPU-seconds per elapsed second were 3.801, 3.648 and 3.621 without a restrictive cap, versus 2.219, 2.215 and 2.168 with the cap. This demonstrates effective throttling in the control. It does not establish a calibrated equivalence to exactly two cores or a transferable mapping for a real detector. The observed capacity was 8.4–11.0% above 2.0 CPU-seconds/s, and no equivalence margin was approved beforehand.

## Memory and child accounting

The 512 MiB commit-cap setting read back as 536,870,912 bytes. Concurrent touched 24 and 48 MiB allocations in an attached process and its descendant produced process working-set snapshots of 47,079,424 and 64,618,496 bytes. Their sum is an overlapping-page-unadjusted snapshot, not a process-tree peak RSS. Before a deliberately over-cap allocation, Windows reported peak job commit 97,378,304 bytes and peak process commit 59,719,680 bytes. The 520 MiB additional allocation raised a memory error, but after the attempted allocation the API reported peak job commit 643,706,880 bytes and peak process commit 584,015,872 bytes. The failure and cap readback are verified. The peak counters exceed the configured cap after the failed allocation. Their transient interpretation remains unresolved and a guarantee that measured peak commit never exceeds the limit is unsupported.

Across the corrected replays, the worker peak working set was 17,739,776–18,083,840 bytes and job peak commit was 11,702,272–12,087,296 bytes. Those are different quantities and cover only the synthetic profile. Host-wide background busy snapshot was 7.2% before the corrected control; no administrative power or virtualization changes were made. Keep OR-02 pending. For strict reproducible two-core capacity, approve a calibrated reference tolerance on this host or select a controlled Linux or WSL2 profile after separate authorization. [CPU API](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_cpu_rate_control_information) · [Memory API](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information)
