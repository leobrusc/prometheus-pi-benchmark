# Dataset governance and reuse policy

Admission requires auditable rights, dataset/source revisions, acquisition date and collection chronology, label construct and attack family, group ancestry, overlap review and exposure evidence. Quarantine unknown or incompatible terms, conflicting labels and unresolved overlap. Canonicalize only for comparison. Check raw/normalized exact duplicates and reviewed near duplicates, derivatives, template and source groups across public sources and all partitions. The existing [audit design](../../validation/DATASET_LINEAGE_AUDIT_REPORT.md) proposes comparison-only NFKC/casefold/whitespace normalization and character 5-shingle screening with short-text review. Validate screening on approved development material and disclose its limits. Group connected components before splitting. Record publication, collection and checkpoint cutoff dates. Unknown checkpoint exposure precludes independent primary claims for that checkpoint.

| Reuse role | Proposed disposition |
| --- | --- |
| Historical training | Permit only with verified rights, attribution and separation from locked evaluation |
| Historical development | Permit with disclosure and disjoint groups. Prior exposure counts as development exposure |
| Historical evaluation | Exclude from primary independent evidence. A separately approved and clearly identified replication may report it |
| New locked evaluation | Require attested exclusions and eligible groups of sufficient precision |
| Repeated operational workload | Permit within randomized pairing using approved records and explicit reuse counts. Security sample size remains based on unique independent units |

Separate group-aware training, development, calibration and confirmatory test pools. Fit feature transforms only on training. Select architecture and hyperparameters on development before threshold calibration. Use a frozen threshold candidate grid and choose the most sensitive cutoff satisfying the approved calibration FPR rule with prespecified tie breaking and multiplicity control. If none qualifies, omit only through a prospective redesign and approval before lock. Assess FPR independently on the locked security cohort. Build paired operational streams from eligible frozen records and preserve counts without treating replay as security replication. Freeze all choices before locked evaluation. Future lineage checks require separate authorization and custodian attestation. No source is admitted by this revision. [Manifest](DATASET_LINEAGE_MANIFEST_SPECIFICATION.md)
