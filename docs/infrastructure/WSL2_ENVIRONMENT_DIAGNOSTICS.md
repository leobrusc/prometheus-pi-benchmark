# WSL2 environment diagnostics

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Observed host and distribution

| Component | Evidence |
| --- | --- |
| Host OS | Windows 11 Pro, build 26300; WSL version output reports Windows 10.0.26300.9974 |
| Host CPU | AMD64/x86-64 Intel Core Ultra 7 265U; 12 physical cores and 14 logical processors |
| Host memory and storage | 33,777,467,392 bytes RAM (31.46 GiB); 14,171,708 KiB free in the diagnostic snapshot; C: had 301,022,412,800 bytes free (about 280 GiB) |
| Virtualization | Hypervisor present. The three CIM firmware/monitor/address-translation flags returned false under the running hypervisor; this does not diagnose BIOS changes or nested virtualization. WSL2 guest launch succeeded |
| Windows features | WSL and Virtual Machine Platform reported InstallState 1 (enabled) |
| Installed WSL | Package 2.7.12.0; Ubuntu is the default and sole listed distribution, generation 2. Initial state stopped; read-only guest commands successfully launched it |
| Configuration | No user .wslconfig file found; guest /etc/wsl.conf reports systemd=true. Guest limits are separately documented |
| Distribution catalog | The online catalog command succeeded and included Ubuntu 26.04 and 24.04 LTS. Existing Ubuntu already meets the distribution requirement |

Read-only methods were wsl --status, --version, --list --verbose, --list --online, Windows CIM and drive inventory, user configuration existence check and a non-root guest shell. No host identifiers beyond architecture, version and processor model were retained. No host feature, distro, BIOS, security, firewall or global WSL setting was changed.

## Administrative gate

No WSL installation, upgrade, distribution conversion or reboot is necessary. No administrative command proposed or executed. Prefer the installed Ubuntu 26.04 LTS over provisioning a second distribution. Python dependency provisioning, a Linux-native project copy and active cgroup tests require independent authorization. [Ubuntu release cycle](https://ubuntu.com/about/release-cycle) · [Linux runtime](LINUX_RUNTIME_QUALIFICATION.md)
