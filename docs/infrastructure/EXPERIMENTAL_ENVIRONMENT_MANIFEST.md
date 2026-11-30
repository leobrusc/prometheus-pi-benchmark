# Experimental environment manifest

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

| Aspect | Qualified infrastructure profile |
| --- | --- |
| Source snapshot | 0fc3e2fdb3d0b8b7f38ffac472bd8387673ee650, 138 regular tracked members |
| Source integrity | Archive and per-file SHA-256 verified independently after transfer, repeated after probes |
| Windows host | Pro build 26300, Intel Core Ultra 7 265U, 12 physical and 14 logical CPUs; 31.46 GiB RAM |
| Guest | Ubuntu 26.04 LTS, WSL 2.7.12.0, kernel 6.18.33.2, x86-64, systemd 259.5 |
| Guest topology and storage | 14 guest logical CPUs, virtual topology 7 cores × 2 threads, ext4 workspace, 4 GiB VM swap |
| Python and installer | Linux managed CPython 3.12.13 via uv 0.13.10; Windows baseline 3.12.13 remains separate |
| Dependencies | 140 Linux resolved pins, editable local package, 141 checked distributions. Linux lock published separately |
| Delegation | User systemd service with cpu, memory and pids; cpuset and io visible at root but not delegated |
| Active treatment | cpu.max 200000 100000, memory.max 536870912, memory.swap.max 0, pids.max 16 |
| Worker configuration | CPU: four busy Python children; memory: one touching child; service: existing single worker, pipe writer and reader; no native inference pools |
| CPU design | Five paired control/treatment blocks, 30 s windows, reversed order on even-numbered pairs |
| Service design | Six paired cohort runs (180/s, 1500 work repeats) plus two low-cost stationary controls (180 and 540/s); 2 s each; seeds 411, 413, 417, 360, 361 |
| Measurement | CLOCK_MONOTONIC, cgroup delta counters and peak, /proc RSS/PSS snapshots, recorded terminal request ledger |
| Active timestamps | 2026-11-30 19:43:15Z through 19:49:09Z |
| Local evidence set | 20 JSON result summaries under `~/.local/share/prometheus-iq02/evidence/active-20261130194315/` |
| Active evidence hash list | SHA-256 c5325121537bf0eb8a5c48353faa7533f61fca46c507462f9efbd8592d9ef727 |
| Limitations | Virtual affinity topology; generalizability of short service runs; shared driver/service budget; no io or cpuset delegation |

Reproduce from the exact tracked source and [Linux lock](../../requirements-linux.txt), and verify the interpreter and environment before execution. Parameters and order are in the [pretest plan](CGROUPS_V2_ACTIVE_CPU_VALIDATION.md), with source hashes in the [transfer manifest](WORKSPACE_TRANSFER_MANIFEST.md). User units and their files were checked absent after all controls. No source or scientific baseline migration occurred.
