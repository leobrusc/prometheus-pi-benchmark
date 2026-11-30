# Research software architecture

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

The existing package provides eight namespace scaffolds. Proposed interfaces consume immutable, versioned records and write artifacts linked by hashes.

| Module | Interface contract |
| --- | --- |
| datasets | Registry revision → validated rows, groups and signed split manifest |
| features | Train rows and configuration → fitted transformer with transform interface |
| models | Candidate specification → estimator with fit and score interfaces |
| training | Development manifests and seeds → fit log, chosen parameters and locked threshold |
| evaluation | Frozen scorer and designated split → predictions, counts and endpoint tables |
| profiling | Frozen pipeline and workload manifest → stage and session measurements |
| analysis | Predictions, profile blocks and settings → estimates, sensitivity and Pareto tables |
| utils | Explicit seed, hash, schema and structured logging functions shared by callers |

```mermaid
flowchart TD
  A["Dataset registry"] --> B["Data validation"] --> C["Deduplication"] --> D["Partitioning"]
  D --> E["Feature engineering"] --> F["Training"] --> G["Evaluation"] --> H["Profiling"]
  G --> I["Robustness evaluation"]
  G --> J["Generalization evaluation"]
  H --> K["Statistical analysis"]
  I --> K
  J --> K
  K --> L["Pareto analysis"] --> M["Scientific reporting"]
```

Registry and partition stages are curator-owned. Configuration-driven interfaces use separate run directories and structured events. Future unit tests cover schema and metric semantics, integration fixtures use inert records, and repeated deterministic work checks hashes. Secure dependency changes follow Phase 00 locking and audits. [Tracking](EXPERIMENT_TRACKING_PROTOCOL.md)
