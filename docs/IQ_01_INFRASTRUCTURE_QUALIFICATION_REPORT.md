# IQ-01 infrastructure qualification report

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Executive summary

**PARTIALLY QUALIFIED.** The existing WSL2 installation starts Ubuntu 26.04 LTS, with unified cgroups v2 and read-only evidence of user systemd delegation for CPU, memory and task count. The project runtime and instrument were not executed in the guest. Active quota and memory enforcement remain unverified. No administrative installation or configuration is required for the observed WSL deployment.

## Baseline and approvals

The Windows repository started clean on private develop at `b8badd8622bc0378d2e6d4ac31e81324da22995e`. Origin develop matched and main was at `848647c72e0b11b620a947775bbda8123182fb4e`. CPython 3.12.13 in the Windows venv was verified. The Phase 01.3 and 01.4 evidence and reference profiling code were reviewed. AUTH-01 authorizes retaining the title; AUTH-02 authorizes discovery; AUTH-03 conditions administrative WSL operations on prior confirmation; AUTH-04 retains JAAI as a conditional venue. The individual voucher remains unconfirmed. [Decision register](validation/RESEARCHER_DECISION_REGISTER.md)

The title remains “Operational Reliability of Lightweight Prompt Injection Detectors Under Resource-Constrained CPU Workloads: An Empirical Benchmark.” The scientific contribution, hypotheses and 40 criteria are unchanged: 32 PASS, 5 PENDING, 2 BLOCKED and 1 FAIL. AC-26 is FAIL, AC-34 PENDING, Phase 01.4 INCOMPLETE and Phase 02 NOT AUTHORIZED. No AETHON material was accessed.

## Observed infrastructure

Windows 11 Pro build 26300, Intel Core Ultra 7 265U, 12 physical cores, 14 logical CPUs and 31.46 GiB installed RAM. Windows WSL and Virtual Machine Platform features were enabled; WSL package 2.7.12.0 ran the existing WSL2 Ubuntu guest, kernel 6.18.33.2, systemd 259.5. Guest Linux is x86-64, has 14 virtual CPUs, approximately 15 GiB RAM and 4 GiB swap. Guest storage uses ext4 and the mounted Windows drive uses 9p. No privileged operations, restart, package installation or system configuration executed. [Host diagnostics](infrastructure/WSL2_ENVIRONMENT_DIAGNOSTICS.md) · [Guest runtime](infrastructure/LINUX_RUNTIME_QUALIFICATION.md)

Root advertises cpu, cpuset, memory, pids and io. The normal shell's /init.scope is nonwritable. The user manager delegates cpu, memory and pids; it lacks cpuset and io delegation. A bounded, transient user-scope probe with candidate per-unit 200% CPU quota, 512 MiB memory and no group swap was proposed for explicit approval. No quota or allocation workload was executed under current authorization. The Windows comparisons therefore use historical Job Object results and distinct Linux accounting semantics. [Cgroups](infrastructure/CGROUPS_V2_QUALIFICATION.md) · [Comparison](infrastructure/WINDOWS_WSL2_COMPARISON.md)

## Instrumentation and runtime blockers

Ubuntu system Python is 3.14.4 and lacks required project/test dependencies; the project pins Python 3.12 as its supported minor line. Syntax inspection of the three reference profiling modules succeeded, while runtime parity and synthetic service portability remain unverified. Linux reports CLOCK_MONOTONIC with 1 ns nominal resolution. Windows tests and Phase 01.4 evidence remain the applicable timing results. Guest swap and its virtual resource topology must be recorded separately from proposed process-group limits. [Portability](infrastructure/REFERENCE_SERVICE_PORTABILITY.md)

Use the installed Ubuntu for subsequent approved qualification and prefer a tracked-only snapshot on guest ext4, a dedicated verified Python 3.12 environment and user-scoped systemd limits. Restrict /mnt/c to inspection during qualification. Authorizations still needed include interpreter/dependency provisioning, workspace export or clone, active cgroup probes, and the synthetic workload in the validated guest. No public service, credentials, VM images, private datasets or unpublished research artifacts were transferred. [Security assessment](infrastructure/INFRASTRUCTURE_SECURITY_ASSESSMENT.md)

## Infrastructure acceptance criteria

| ID | Requirement | Verification method | Observed evidence | Status | Limitation and remaining authorization |
| --- | --- | --- | --- | --- | --- |
| IQ-01.01 | Windows host diagnosed | CIM, WSL CLI and storage checks | Host edition, topology, capacity and virtualization evidence inventoried | PASS | Dynamic capacity is point-in-time |
| IQ-01.02 | WSL2 availability verified | Query and launch installed guest | Ubuntu generation 2 boots and answers read-only probes | PASS | No administrative action needed |
| IQ-01.03 | Linux runtime qualified | Inspect interpreter and dependencies | Python 3.14.4; required 3.12 environment absent | BLOCKED | Approve interpreter, workspace and dependency provisioning |
| IQ-01.04 | Cgroups v2 controllers verified | Mount, control files and user delegation | Root exposes all five relevant controls; user delegation CPU/memory/pids | PASS | cpuset and io absent from user delegation; no modification |
| IQ-01.05 | CPU quota behavior qualified | Candidate throttled and uncapped comparison | Readable counters and delegation only | BLOCKED | Active-test approval and bounded execution |
| IQ-01.06 | Memory accounting and limits qualified | Measure controlled touched allocation and event counters | Ambient memory/swap counters readable | BLOCKED | Active-test approval and scoped limit verification |
| IQ-01.07 | End-to-end instrumentation validated | Guest synthetic integration and ledger | Windows baseline available and guest clock metadata read | BLOCKED | Approved guest runtime and test |
| IQ-01.08 | Reference service portability verified | Static inspection then runtime integration | Three modules parse under guest system Python; dependencies absent | BLOCKED | Approved guest environment and functional test |
| IQ-01.09 | Reproducible environment documented | Record OS, provenance and pins | Host/guest inventory and candidate provisioning plan | PENDING | Qualify and record exact Linux runtime/dependency resolution |
| IQ-01.10 | Infrastructure recommendation supported | Compare observed options and relevant upstream guidance | Existing WSL2 plus native ext4 recommended conditionally | PASS | No comparative runtime benchmark |

## Engineering checks and Git

Windows pytest (15 tests), Ruff, Bandit, pip check and pip-audit passed. pip-audit excluded the unpublished local distribution from registry lookup; Bandit scanned its source. No Linux package checks were possible in the existing guest environment. Seven English Markdown documents were added and the decision register was updated. Commit, push and CI await explicit IQ-01 publication approval. No code or historical phase reports were modified.
