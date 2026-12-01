# Dataset lineage manifest specification

Candidate schema only. Use versioning, access control and a signed custodian disposition. Each record links to immutable dataset and source metadata.

| Field | Type and rule |
| --- | --- |
| Dataset identifier, source identifier, source version | Stable pseudonymous record scope plus immutable source revision |
| License, acquisition date | Audited terms reference and ISO 8601 UTC date |
| Record identifier | Locally unique opaque string |
| Content fingerprint, normalized fingerprint | Versioned, domain-separated keyed digests for raw and comparison-normalized content |
| Source-group identifier, attack-family identifier | Controlled pseudonymous group and taxonomy handles |
| Language | BCP 47 code or unknown |
| Split assignment | training, development, calibration, confirmatory, workload, excluded or quarantine |
| Known AETHON overlap, known public benchmark overlap | confirmed, none detected within audited scope, unknown or unassessed |
| Pretraining exposure status | confirmed, plausible, not detected within documented scope or unknown, with checkpoint-specific evidence |
| Eligibility decision, exclusion reason | proposed, eligible, ineligible or quarantined with controlled reason and approval provenance |

Use the authorized custodian's private matching environment, purpose-limited key storage and access logging. Shared matching requires custody approval and compatible normalization. Unsalted hashes of predictable content can be guessed, so keep digests, identifiers and matching keys private. Release disclosure-reviewed aggregate counts and audited scope, suppressing small identifying strata. Keep normalization/key versions and audit methods reproducible within custody. This specification contains no corpus records.
