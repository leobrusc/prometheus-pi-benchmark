# Experiment metadata schema

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

| Group | Required fields |
| --- | --- |
| Identity | Schema version, run ID, stage, UTC start/end, status, parent run ID or null |
| Code | Git commit, working tree state, package version and entry point |
| Environment | Python and OS versions, package lock hash, backend, hardware, thread/affinity, power settings |
| Inputs | Configuration SHA-256, dataset registry revision, split SHA-256, artifact digests, applicable rights IDs |
| Determinism | Split, fit, workload and analysis seeds where relevant; deterministic flags and exceptions |
| Evaluation | Candidate ID, threshold and its provenance, workload/split ID, endpoint definitions |
| Outputs | Artifact role, relative URI, byte length, SHA-256, access policy, status or failure reason |

Use UTC ISO 8601 timestamps and typed finite numeric values. Distinguish null, unavailable and inapplicable with reason fields. Retain the sealed-test authorization independently of runtime logs.
