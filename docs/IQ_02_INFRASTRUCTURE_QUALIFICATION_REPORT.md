# IQ-02 infrastructure qualification report

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## 1. Executive summary and final verdict

**QUALIFIED for the tested user-scoped, synthetic infrastructure profile.** The installed Ubuntu in WSL2 ran exact CPython 3.12.13 from a user-local environment, with verified tracked source on ext4. Active controls confirmed CPU bandwidth and bounded memory enforcement. The existing reference service executed through Linux pipes with complete request accounting. This verdict applies to the tested scope and retains known portability and comparison limits. Scientific limits, hypotheses and budgets remain unapproved.

## 2. Authorizations, initial state and IQ-01 checkpoint

Started on private canonical develop at `b8badd8622bc0378d2e6d4ac31e81324da22995e` with the seven local IQ-01 publications and register change awaiting publication. Inspected the required documents, tracked and staged inventories, and preserved both workspace and main. IQ-01 was committed separately as `0ef886b4829f7f9469e763c3d9c7d7318c064c56` and its Windows CI passed before IQ-02 modifications. AUTH-01–AUTH-04 were preserved and AUTH-05–AUTH-16 recorded. No new administrative authority was needed. [Decision register](validation/RESEARCHER_DECISION_REGISTER.md) · [IQ-01 CI](https://github.com/leobrusc/prometheus-pi-benchmark/actions/runs/46496580818)

## 3. WSL, runtime, workspace and transfer

Verified Windows build 26300, 12 host physical cores, 14 logical CPUs and 31.46 GiB RAM. Ubuntu 26.04 LTS started under WSL 2.7.12.0 and kernel 6.18.33.2, with systemd 259.5, 14 guest CPUs, about 15 GiB RAM and 4 GiB VM swap. Verified the Linux ext4 destination and separated it from the canonical Windows repository. Installed native uv 0.13.10 from the official SHA-256-verified archive and managed CPython 3.12.13 without replacing the Ubuntu system Python 3.14.4. Independently validated the Git archive and all 138 individual file hashes, before and after activity. [Transfer](infrastructure/WORKSPACE_TRANSFER_MANIFEST.md) · [Python and provenance](infrastructure/LINUX_PYTHON_ENVIRONMENT.md)

Resolved the pyproject development extra against existing Windows constraints using Linux wheels, with Windows-only dependencies excluded by resolution and shared pins retained. Installed the local package editably. The reproducible Linux pin set has 140 entries, with platform-specific differences recorded. [Linux lock](../requirements-linux.txt)

## 4. Cgroups v2 enforcement, memory and containment

The user manager delegated cpu, memory and pids. cpuset and io remained visible at root and unavailable in the tested delegation. The first no-load setup attempt found no cpu.max in the default control unit. Applying identical default CPU weight in both conditions activated the delegated controller before data collection, preserving the frozen thresholds.

Five independent 30-second treatment windows under `200000 100000` consumed 1.999834–1.999935 CPU-seconds/s, within the frozen ±5% tolerance. Unrestricted safe controls consumed 3.999454–4.000307 CPU-seconds/s. The capped units throttled in all 300 observed periods per repetition. Reported capacity is bandwidth, without dedicated physical-core or SMT guarantees. [CPU evidence](infrastructure/CGROUPS_V2_ACTIVE_CPU_VALIDATION.md)

At the 512 MiB memory limit with zero group swap, the 128 MiB control succeeded and the bounded above-limit request acknowledged 496 MiB before a local worker OOM. The collector survived; final cgroup peak was exactly 536,870,912 bytes in this trial. RSS sum and PSS sum were separately sampled and reported, with shared-page and transient-peak limitations. All 20 completed units had bounded children and were collected. A separate post-run check found no residual IQ-02 unit or cgroup, including the aborted initialization check. [Memory enforcement](infrastructure/CGROUPS_V2_ACTIVE_MEMORY_VALIDATION.md) · [Tree accounting](infrastructure/PROCESS_TREE_MEMORY_ACCOUNTING.md)

## 5. Reference service and Windows comparison

Eight synthetic Linux sessions exercised the unchanged reference runtime. All 3,600 scheduled arrivals reconciled to terminal outcomes and crossed-process timestamp intervals were nonnegative. At 180/s, the three paired cohorts produced 1,073/1,080 timely stationary and 779/1,080 timely burst responses, with timeout, late and rejection counts retained. The 540/s light control had four rejections. Group resources include the Linux driver, unlike the Windows placement arrangement. Cgroup charge, Windows commit and process RSS measure different quantities. The results are platform-specific synthetic observations with no causal attribution to the operating system or scientific SLO approval. [Linux instrumentation](infrastructure/LINUX_REFERENCE_SERVICE_VALIDATION.md) · [Platform comparison](infrastructure/WINDOWS_WSL2_COMPARISON.md)

## 6. Multiplatform checks, security and reproducibility

Windows and Linux each passed 21 pytest tests, Ruff, Bandit and dependency consistency checks. The dependency audits found no reported known vulnerabilities in the audited distributions and skipped the unpublished local package. Scope-specific authority, vetted downloads, transferable source inventory, counters, seeds and package versions are documented. No host administrator operation, source migration, credential transfer, exposed listener, third-party scientific corpus or thesis access occurred. [Tests](infrastructure/MULTIPLATFORM_TEST_REPORT.md) · [Security](infrastructure/INFRASTRUCTURE_SECURITY_ASSESSMENT.md) · [Manifest](infrastructure/EXPERIMENTAL_ENVIRONMENT_MANIFEST.md)

## 7. Infrastructure acceptance matrix

IQ-01 history was 4 PASS, 5 BLOCKED and 1 PENDING. IQ-02 evaluates only these ten technical requirements.

| ID | Requirement | Previous status | Verification | Observed evidence | Current status | Limitation and evidence |
| --- | --- | --- | --- | --- | --- | --- |
| IQ-01.01 | Windows host diagnosed | PASS | CIM and exact CLI readback | OS, host topology and RAM reconfirmed | PASS | Capacity is time-varying. [Host diagnostics](infrastructure/WSL2_ENVIRONMENT_DIAGNOSTICS.md) |
| IQ-01.02 | WSL2 availability verified | PASS | Boot and read guest kernel, arch and init | Existing Ubuntu WSL2 and systemd worked | PASS | Virtual topology only. [Manifest](infrastructure/EXPERIMENTAL_ENVIRONMENT_MANIFEST.md) |
| IQ-01.03 | Linux runtime qualified | BLOCKED | Verify executable/version and dependency consistency | Native isolated 3.12.13 exact and installed pins | PASS | Linux/Windows builds differ. [Python](infrastructure/LINUX_PYTHON_ENVIRONMENT.md) |
| IQ-01.04 | Cgroups v2 controllers verified | PASS | Read mount, user delegation and active chain | cpu, memory, pids used successfully | PASS | cpuset/io visible outside delegation. [CPU](infrastructure/CGROUPS_V2_ACTIVE_CPU_VALIDATION.md) |
| IQ-01.05 | CPU quota behavior qualified | BLOCKED | Counter deltas in frozen treatment/control design | All 5 capped runs within tolerance and throttling observed | PASS | No dedicated core placement. [CPU](infrastructure/CGROUPS_V2_ACTIVE_CPU_VALIDATION.md) |
| IQ-01.06 | Memory accounting and limits qualified | BLOCKED | Touched allocation, events, RSS/PSS and cleanup | Local worker OOM at bounded charge; zero group swap observed | PASS | Sampling can miss transients. [Memory](infrastructure/CGROUPS_V2_ACTIVE_MEMORY_VALIDATION.md) |
| IQ-01.07 | End-to-end instrumentation validated | BLOCKED | Run synthetic sessions and reconcile timestamps/outcomes | All 3,600 intended arrivals accounted for | PASS | Short windows and shared driver budget. [Workload](infrastructure/LINUX_REFERENCE_SERVICE_VALIDATION.md) |
| IQ-01.08 | Reference service portability verified | BLOCKED | Linux pipe integration and full test suite | Unchanged Windows-compatible implementation ran in WSL2 | PASS | Platform counters use different scopes. [Tests](infrastructure/MULTIPLATFORM_TEST_REPORT.md) |
| IQ-01.09 | Reproducible environment documented | PENDING | Audit source and freeze pins, clocks and parameters | Versioned Linux lock and verified manifests | PASS | Per-wheel hashes not required by original lock. [Manifest](infrastructure/EXPERIMENTAL_ENVIRONMENT_MANIFEST.md) |
| IQ-01.10 | Infrastructure recommendation supported | PASS | Compare direct evidence and confounders | User-scoped WSL2/ext4 profile qualified | PASS | General platform superiority unresolved. [Comparison](infrastructure/WINDOWS_WSL2_COMPARISON.md) |

**10 PASS for the tested technical scope.** A nondelegated controller was not silently substituted for a delegated limitation.

## 8. Recommended infrastructure and preserved scientific gates

Use the verified native-ext4 Ubuntu WSL2 workspace and isolated CPython 3.12.13 for local technical work. Retain Windows as canonical Git source. Use transient user units for the tested `200000 100000` CPU quota, 512 MiB charged memory and zero group swap. Guest affinity/topology and isolated generator placement remain relevant when designing future scientific measurements. The results authorize no detector training, scientific data collection, modified protocol or new phase.

AC-26 remains FAIL, AC-34 PENDING, Phase 01.4 INCOMPLETE, and Phase 02 NOT AUTHORIZED. The scientific title “Operational Reliability of Lightweight Prompt Injection Detectors Under Resource-Constrained CPU Workloads: An Empirical Benchmark” and conditional JAAI destination remain intact; individual voucher terms are unconfirmed.

## 9. Files, version history and CI

IQ-01 added seven documents and updated the decision register. IQ-02 adds nine infrastructure/report documents, one bounded probe, one test module and one Linux lock, and updates comparison, security and the decision register. The implementation snapshot is `0fc3e2fdb3d0b8b7f38ffac472bd8387673ee650`. The final reporting revision and corresponding exact-commit CI are identifiable in this report's path history and develop workflow. Private develop is the only publication target; main's protected reference is `848647c72e0b11b620a947775bbda8123182fb4e`. [Develop CI](https://github.com/leobrusc/prometheus-pi-benchmark/actions/workflows/ci.yml?query=branch%3Adevelop)
