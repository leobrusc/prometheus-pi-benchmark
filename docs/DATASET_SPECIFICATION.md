# Dataset specification

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Admit sources with a traceable release, applicable rights, a reproducible label mapping, suitable context and enough independent groups for the intended endpoint. Exclude unexplained mixtures, inherently ambiguous role-dependent fragments, unusable rights, train/test overlap that cannot be separated, and sole jailbreak labels without evidence of instruction manipulation. Allow benign-only sources for FPR estimates with explicit denominators.

| Field | Type and requirement |
| --- | --- |
| sample_id | Required unique stable string derived from a source revision and source record key |
| text | Required nonempty UTF-8 text, stored in controlled data storage |
| label | Required integer 0 benign or 1 injection in analysis set; unresolved records quarantined |
| source_dataset, source_version | Required registry ID and immutable revision |
| original_sample_id | Nullable source ID; use documented row locator at pinned revision when absent |
| attack_family, language | Nullable taxonomy ID and BCP 47 tag; unknown values explicit; no family needed for benign samples |
| provenance, license | Required source locator, parent record and collection metadata where available; rights identifier |
| group_id, split | Required after grouping; immutable partition assignment |
| content_hash | Required SHA-256 of exact UTF-8 bytes, with a distinct optional normalized digest |
| input_channel, parent_sample_id, timestamp | Optional structured role, variant linkage and reliable observation time |

Validate uniqueness, enum and reference constraints, label counts and class-by-source coverage. Preserve original source split in provenance. [Configuration](../configs/dataset_protocol.yaml) · [Source candidates](DATASET_CANDIDATES.md)
