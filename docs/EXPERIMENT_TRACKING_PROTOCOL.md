# Experiment tracking protocol

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Create immutable run IDs and write configuration plus dataset, split, runtime and code identifiers at launch. Track stage transitions, parent run for retries, start/end time, status, resource measurements and failure reasons. Separate development, calibration, locked test and profiling runs. Use typed event logs and append-only result manifests with SHA-256. Reruns receive new IDs. Store paths relative to approved artifact roots. Record exact run IDs and deduplication policy in analysis manifests. [Metadata](EXPERIMENT_METADATA_SCHEMA.md)
