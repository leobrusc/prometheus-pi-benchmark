# Qualified Linux Python environment

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Observed interpreter and toolchain

Installed Astral uv 0.13.10 as a native x86-64 Linux executable at `~/.local/bin/uv`. Used the official release metadata (stable, non-prerelease), downloaded its official tarball to a temporary directory and verified SHA-256 `bf65ac1a0af10f92c522d91ac096c7c0a39657647b155577e7836c2cbbb4526c`. Inspected the archive member list and checked the extracted binary architecture before installation. No remote installer script was executed. [Astral release](https://github.com/astral-sh/uv/releases/tag/0.13.10)

uv listed and installed CPython 3.12.13 linux-x86_64-gnu from its managed download catalog (32.6 MiB). Interpreter provenance is the uv-managed Astral standalone distribution, with build timestamp 2026-08-07 and Clang 22.1.3 in the runtime banner. The managed executable is under `~/.local/share/prometheus-iq02/python`; the project executable is `~/research/prometheus-pi-benchmark/.venv/bin/python`. Ubuntu `/usr/bin/python3` was verified again as 3.14.4. No shell initialization, Windows Python or system Python changed. The runtimes match the CPython version, with platform-specific builds. [uv Python documentation](https://docs.astral.sh/uv/guides/install-python/)

## Dependency resolution

Created a seeded Linux venv, resolved the existing pyproject development extras under the existing Windows lock constraints using `uv pip compile ... --only-binary :all:`, synced the Linux resolution as binary wheels, and installed the tracked project editably without adding dependencies. The Linux lock requires pexpect 4.9.0 and ptyprocess 0.7.0; the Windows-only colorama and pywinpty pins were not selected. The Linux resolution includes pip 26.3 and setuptools 84.2.1, which the original Windows lock lists separately as packaging tools. Existing shared pins were retained; extras-bearing constraint keys converge to canonical names in the emitted Linux resolution.

The Linux lock and freeze stay in the local IQ-02 evidence directory. Their SHA-256 values are `b745e5e80092694893d1aee584ca61fc5ba9957953a5e26a1ca2a428467cd49e` and `d8c2c7f2927dbd88de87c43c395b3640a29b289492c5b0ded03d7509c6865d8e`. These are manifest digests; the baseline lock lacks package-level hashes and this resolution was not installed with a per-wheel `--require-hashes` policy. uv checked 141 installed distributions, and pip check found no broken requirements. No deep learning dependencies were added. [Test evidence](MULTIPLATFORM_TEST_REPORT.md)
