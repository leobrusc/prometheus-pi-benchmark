# Linux runtime qualification

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Observed runtime

Ubuntu 26.04 LTS (Resolute Raccoon), x86-64, kernel 6.18.33.2-microsoft-standard-WSL2. PID 1 is systemd 259.5 and the non-root user manager responds. The guest exposes 14 CPUs in a virtual topology of seven cores with two threads per core. This differs from the host's reported physical topology. Guest memory was approximately 15 GiB total and 14 GiB available, with 4 GiB guest swap. The Linux root is ext4; /mnt/c is a 9p Windows-backed mount. Reported guest volume capacity is virtual and does not supersede the host disk free-space limit.

Only native /usr/bin/python3 3.14.4 was verified; python3.12 and native uv were not detected. The Python probe found venv but no ensurepip, pip, pytest or psutil. The pip3 and pyenv names seen in PATH point to Windows tools and are excluded from Linux qualification. The package requires Python >=3.12,<3.13. Linux 3.14 parsed the three profiling source files as syntax, with no module execution. Package import, environment parity, dependency installation and Linux engineering checks remain blocked.

## Candidate provisioning plan, pending separate approval

Use a dedicated Linux-native workspace and venv after approval of a tracked-only local export or authenticated clone. Local export avoids copying Git credentials and untracked contents. Record the exact commit, verified archive checksum, Linux filesystem, tool versions and dependency resolution. Retain the Windows repository and venv. Use a vetted, pinned upstream CPython 3.12.13 Linux x86-64 distribution if its archive and checksum are approved. Prefer an approved compatible 3.12 patch if exact parity is impracticable, and report the divergence. Never replace the Ubuntu system Python. [Upstream standalone build formats](https://github.com/astral-sh/python-build-standalone/blob/main/docs/running.rst)

After verifying the approved interpreter and checking the pins against Linux, the proposed commands below would run from the approved exported Git snapshot. They are not executed.

```sh
"$APPROVED_PYTHON312" -m venv .venv-linux
.venv-linux/bin/python -m pip install -r requirements.txt
.venv-linux/bin/python -m pip install --no-deps -e .
.venv-linux/bin/python -m pip check
```

The user-local operation needs network access to the approved artifact and Python package registries, and a planning allowance of 3 GiB for the interpreter, environment and caches before measuring. It requires no system privileges or reboot. Cleanup would remove only approved generated directories after verifying their paths. Pin and verify bootstrap artifacts before execution; resolve any incompatible Linux pins into a separate reviewed lock and retain the Windows lock. The approved source revision and exact interpreter download/checksum are prerequisites to a provisioning request. [Workspace comparison](WINDOWS_WSL2_COMPARISON.md)
