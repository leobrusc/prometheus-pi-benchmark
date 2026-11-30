# Infrastructure security assessment

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Scope and controls

Diagnostics ran with the existing Windows and WSL user accounts. The only catalog network operation was the official WSL distribution list, plus read-only GitHub baseline verification and existing dependency advisory lookup. No privileged system changes, reboot, external listener, credential copy, data acquisition, thesis access, filesystem migration or installation was performed. The existing service uses local pipes.

WSL exposes Windows-mounted paths and inherited executable paths. Use explicit Linux executables, a user-scoped unit and a dedicated Linux-native workspace if approved. Keep the Windows virtual environment and native caches separate. A tracked-only commit snapshot should omit `.git`, credentials, configuration containing personal identifiers and unpublished data. Do not copy raw process environments, registry exports or unfiltered diagnostics to the repository. Use public source and digest verification for any approved installer or interpreter archive.

Future probes must use temporary systemd units, attach only disposable workers, apply wall-time, memory and task bounds, record actual settings and reap the processes without editing global configuration. The active test approval is separate from browsing or reading cgroup counters. Publish only curated aggregate measurements. Approval to create the Linux environment or run its tests is distinct from approval to commit and push. [Delegation](CGROUPS_V2_QUALIFICATION.md)

## IQ-02 execution controls

The researcher approved user-local installation, tracked-only transfer and bounded synthetic activity. uv was installed from an official stable release with a verified SHA-256; the managed Python and wheel packages were resolved in isolated user directories. No root or global system configuration was used. The source archive was checked against the exact tracked inventory and independently hashed in both environments. Linux stores the ext4 workspace and sanitized raw synthetic summaries under the user's ownership. No credential or private corpus entered the workspace.

Active probes use disposable user units, a 45-second unit runtime limit, a 55-second outer watchdog, task limit of 16, 512 MiB memory limit and no group swap. The probe checks the expected service name and inherited bounds before load, enforces fixed worker/step counts and reaps workers. Runtime resource failures are retained as evidence. The pipe service uses no listening sockets and all ledger payloads are synthetic. No extra security exception was introduced into Bandit. [Transfer](WORKSPACE_TRANSFER_MANIFEST.md) · [CPU controls](CGROUPS_V2_ACTIVE_CPU_VALIDATION.md)

The active sequence completed 20 bounded units. The over-limit test triggered one local worker kill while its collector survived. All 20 result records report only the collector remaining before shutdown; a separate user-manager and cgroup-subtree check found no residual IQ-02 units after the run, including the failed initial setup attempt. Guest available memory remained about 14 GiB. Native Python and installed dependencies stayed in user-local directories.
