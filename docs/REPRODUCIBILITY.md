# Reproducibility and open science

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Preserve the Phase 00 Windows x64 CPython 3.12.13 environment and requirements lock. Record package inventory and lock SHA-256, OS and Python patch versions, CPU/RAM, thread caps, power settings, checkpoint and tokenizer revisions. Future dependency changes use the established Windows lock workflow and audited CI. Pin random seeds by function, including partition, training, order and resampling. Document deterministic operation limits and repeat expected material changes across training seeds.

Link each result to a clean Git commit, signed configuration digest, data and split hashes, run manifests and frozen analysis inputs. Save table-generation settings and intermediate summary tables for reconstruction. Dataset and model cards describe intended use and limitations. Evaluate local manifest storage first, MLflow for access-controlled tracking, DVC for externally held immutable data pointers and Zenodo or software DOI for approved releases. No tooling adoption is approved. [Metadata](EXPERIMENT_METADATA_SCHEMA.md) · [Reporting checklist](REPRODUCIBILITY_CHECKLIST.md) · [Pineau et al.](https://jmlr.org/papers/v22/20-303.html)
