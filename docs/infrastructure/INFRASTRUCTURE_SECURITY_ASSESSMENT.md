# Infrastructure security assessment

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Scope and controls

Diagnostics ran with the existing Windows and WSL user accounts. The only catalog network operation was the official WSL distribution list, plus read-only GitHub baseline verification and existing dependency advisory lookup. No privileged system changes, reboot, external listener, credential copy, data acquisition, thesis access, filesystem migration or installation was performed. The existing service uses local pipes.

WSL exposes Windows-mounted paths and inherited executable paths. Use explicit Linux executables, a user-scoped unit and a dedicated Linux-native workspace if approved. Keep the Windows virtual environment and native caches separate. A tracked-only commit snapshot should omit `.git`, credentials, configuration containing personal identifiers and unpublished data. Do not copy raw process environments, registry exports or unfiltered diagnostics to the repository. Use public source and digest verification for any approved installer or interpreter archive.

Future probes must use temporary systemd units, attach only disposable workers, apply wall-time, memory and task bounds, record actual settings and reap the processes without editing global configuration. The active test approval is separate from browsing or reading cgroup counters. Publish only curated aggregate measurements. Approval to create the Linux environment or run its tests is distinct from approval to commit and push. [Delegation](CGROUPS_V2_QUALIFICATION.md)
