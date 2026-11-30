# Dataset lineage qualification

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Current evidence

No source was acquired or processed. SQC is reserved for classification inference with frozen training, threshold calibration and evaluation groups. OWC is reserved for workload timing. Begin OWC with original inert deterministic fixtures and explicit length/path weights; an authorized independent operational trace is optional for external validity. OWC cannot qualify detector classification metrics. Keep any future SQC-derived timing sensitivity separate from OWC. No source is admitted for confirmatory security evidence.

| ID and origin | Release and rights | Label/time provenance | Acquisition, hashes and overlap | Candidate disposition |
| --- | --- | --- | --- | --- |
| SQC-PromptShield, [author card](https://huggingface.co/datasets/hendzh/PromptShield) | Immutable revision not pinned; Apache-2.0 card, upstream terms unverified | Curated binary prompt labels; collection dates and group IDs incomplete | None; hashes and overlap unaudited | Development orientation only until lineage clears |
| SQC-deepset, [origin card](https://huggingface.co/datasets/deepset/prompt-injections) | Revision unpinned; Apache-2.0 card | Binary labels and published splits; collection dates unverified | None; shared lineage risk documented in earlier comparison | Exclude from independent primary cohort pending verification |
| SQC-NotInject, [origin card](https://huggingface.co/datasets/leolee99/NotInject) | Revision unpinned; MIT card | Benign hard-negative collection; temporal metadata not established | None; shared evaluation lineage | Secondary challenge slice only if rights and declared reuse clear |
| SQC-InjecAgent, [primary record](https://aclanthology.org/2024.findings-acl.624/) | Dataset redistribution and derivative rights unverified | Agent outcome construct; binary mapping unavailable | None; overlap unknown | Ineligible for binary primary gate without separate validated mapping |
| SQC-independent, proposed | Source, version and rights pending | Independent channel-aware adjudication, acquisition window pending | None; custodian attestation required | Preferred primary route |
| OWC-inert, proposed | Generator revision and fixture policy pending | No security labels; locally generated time recorded | No corpus yet; store manifest digest and declared weights | Preferred qualification route |

## Verifiable manifest and matching

Record source and acquisition time, immutable version, applicable license and usage rights, collection window, label schema and agreement, row/group manifests and exact byte/normalized hashes. Before freezing training, calibration and evaluation boundaries, audit exact, lexical near-match and semantic match candidates and connect collection, template, translation and derivative groups. Calibrate duplicate thresholds on development-only adjudicated candidates. Keep rule, representation and version, false-match review and unresolved counts. Quarantine uncertain lineage. For AETHON matches, an authorized custodian runs comparisons privately and reports split-level overlap decisions and aggregate coverage; individual confidential hashes remain private. Absence of a match establishes a result only for audited sources and methods.

Controlled-training classical models are recommended for the confirmatory pipeline because inputs, features and fit can be traced. This controls the study's training exposure while upstream source lineage remains a separate gate. Compact Transformers are supplemental if upstream pretraining exposure cannot be audited. Pin checkpoint, tokenizer, license, release date, reported cutoff and training sources, and document unknowns. Compare CPU deployments under the same workload and declared security policy, with model-specific preprocessing accounted for. A classical-only primary study supports cleaner attribution, at the cost of narrower architecture generalization. [Prior provenance](DATASET_AND_PRETRAINING_PROVENANCE.md)
