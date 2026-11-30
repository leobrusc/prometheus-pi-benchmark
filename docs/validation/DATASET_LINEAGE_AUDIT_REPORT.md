# Private dataset lineage audit report

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Execution status

The researcher elected to await source definition and an authorized AETHON manifest. No acquisition, parsing, checksumming of corpus content, local duplicate matching or confidential-data export occurred. No candidate was assessed against AETHON records. There are no observed match counts. The Phase 01.3 documentary comparison remains evidence of known shared source concerns, with no sample-level inference. [Lineage qualification](DATASET_LINEAGE_QUALIFICATION.md)

## Reproducible audit design pending authorization

Verify publisher identity, disclosure of source collections, immutable revision, licensing and scope of permitted uses, original labels, collection method and time coverage before authorized acquisition. Record UTC timestamp, file digest, collection and derivative identifiers, original label meaning, restrictions and split lineage. Separate checksums of exact UTF-8 records from normalized comparison keys. Use SHA-256 locally on raw bytes and on comparison-only NFKC/casefold/whitespace-normalized text. Preserve original text and labels for interpretation. Review normalization collisions.

Retrieve approximate candidates with character 5-shingle Jaccard similarity, proposed threshold 0.80 for texts with at least five shingles, with an edit-similarity review path for short strings. Screen proposed thresholds from 0.70 to 0.90 on approved development pairs, including transformed and template-sharing pairs. Have the custodian adjudicate templates and derived or multilingual variants using collection metadata and local review. Report sensitivity, reasons for exclusions, unknown collection dates and matches spanning training, calibration or evaluation. Treat thresholds as audit screening parameters, with no implication of complete near-duplicate retrieval. Join confirmed duplicate/derivative groups before splitting. Quarantine unresolved provenance and conflicting labels.

The custodian performs matching privately and shares approved aggregate counts, dataset-level coverage, methods and a signed disposition. Individual records, fingerprints, confidential sample counts that could identify records and raw thesis material remain private. Absence of matches concerns the audited sources and methods only. [Admission](DATASET_ADMISSION_MATRIX.md)
