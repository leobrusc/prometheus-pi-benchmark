# Workspace transfer manifest

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

Source is canonical Windows develop at `0fc3e2fdb3d0b8b7f38ffac472bd8387673ee650`, the bounded-probe implementation checkpoint. The exact source tree was inspected with git ls-tree and exported using git archive. The user-owned Linux destination `~/research/prometheus-pi-benchmark` was absent before creation; its mount was verified as ext4 and the directory created with mode 0700. Installation and measurements used that native workspace.

| Manifest item | Observed value |
| --- | --- |
| Transfer time | 2026-11-30T19:40:25Z |
| Source revision | 0fc3e2fdb3d0b8b7f38ffac472bd8387673ee650 |
| Regular tracked files | 138 |
| Archive SHA-256 | 9aae13e5d94eb7ecfa38e384e14cd2fda598838851bf881f21064c29ca54bc90 |
| Per-file SHA-256 list digest | b890385d59161294c1c2b7b8819375e91618ba9546ec2ff5a9c7ebbe88820a01 |
| Local per-file manifest | `~/.local/share/prometheus-iq02/evidence/source-files.sha256` |

Archive members were checked against the complete exact Git tree and verified as regular files. The archive digest was independently checked inside Ubuntu before extraction; all 138 individual paths and byte digests matched after extraction. Credential stores, .git metadata, venvs, raw data and untracked material were outside the archive. The only environment template was the tracked placeholder. Windows transfer temporaries were removed from their exact paths. The Linux environment was created after source verification. No Linux checkout publishes changes. [Environment](LINUX_PYTHON_ENVIRONMENT.md)
