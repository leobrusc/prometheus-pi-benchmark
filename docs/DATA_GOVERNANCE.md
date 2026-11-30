# Data governance

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Registry approval precedes acquisition. Record source revision and export/filter parameters, consent or collection rationale, source-specific licenses including upstream components, permitted training/evaluation/sharing and access date. Hash raw files, row manifests, partition files and derived artifacts with SHA-256. Verify file hashes before reuse and keep raw instances immutable.

Keep raw/interim/processed data in existing ignored directories or approved restricted storage. Separate data access roles for curation, development and test release. Restrict personal or confidential content to authorized reviewers; quarantine suspected credentials or sensitive identifiers and log redaction decisions by ID. Publish only rights-cleared derivatives or reconstruction manifests. Researcher sets retention/deletion and institutional review before acquisition. [Dataset card](DATASET_CARD_TEMPLATE.md)
