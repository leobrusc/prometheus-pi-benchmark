# Computational budget estimation

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Model and assumptions

Let M models, C selected resource configurations, W workload profiles, A tested rates and R independent sessions form the selected design. Full crossings count M×C×W×A×R sessions. Each nominal slot is 30 s warm-up, 120 s measurement, 15 s cooldown and 15 s startup/drain allowance (180 s). Add 20% contingency. Wall time assumes serial service execution. CPU reservation-hours multiply service wall time by the assumed two core-equivalents and add a separate one-core driver allowance. These are planning upper allocations, not measured utilization. Estimate actual CPU-hours from per-process CPU time during runs.

| Scenario | Model × resource × profile × rates × reps | Sessions | Wall h nominal / +20% | Planned CPU-core-h with contingency | Raw storage ceiling |
| --- | --- | ---: | ---: | ---: | ---: |
| Minimum | 1 × 1 × 2 × 3 × 12 | 72 | 3.6 / 4.32 | 12.96 | 1.73 GB |
| Intermediate | 2 × 2 × 2 × 4 × 12 | 384 | 19.2 / 23.04 | 69.12 | 9.22 GB |
| Complete candidate | 2 × 3 × 2 × 5 × 20 | 1,200 | 60 / 72 | 216 | 28.80 GB |

Raw storage assumes at most 500 × 120 recorded arrivals and 400 bytes per request across compact event fields; add at least 20% for workload manifests, telemetry and restart artifacts. Include dedicated SQC storage and training/search budgets separately after data eligibility. Where allocating four service cores, replace the table's two-core assumption with actual weighted quotas. Resource and rate tiers are selected in a small independent screening stage before verification, rather than fully crossing every candidate. The totals exclude screening, synthetic qualification, and detector training. Lower the grid or broaden intervals before committing an insufficient inference budget. [Design](WORKLOAD_DESIGN_SPECIFICATION.md)

## Phase 01.4 timing update

The six paired two-second synthetic sessions consumed 15.449 wall seconds in total, including setup, warm-up and drain. Service CPU time across their measurement intervals and drain was approximately 5.766 seconds (0.00160 CPU-hours), excluding driver CPU. All eight corrected replays took 20.632 wall seconds; individual corrected sessions took 2.558–2.597 seconds. Per-run excess over the scheduled two-second window was 0.558–0.597 seconds. This estimate includes synthetic startup, warm-up, drain and shutdown in this host and does not estimate real-model initialization.

Retain the conservative 180-second slot and 20% contingency: 72, 384 and 1,200 sessions still reserve 4.32, 23.04 and 72 wall hours, respectively. The previous nominal combined allocations of 12.96, 69.12 and 216 CPU-core-hours assume two service and one driver core-equivalent. Calibrate those allocations after choosing the reference host; they are reservation estimates, not measured utilization. Startup overhead alone does not warrant shrinking the slot, because the majority of its budget covers scientifically required long windows and controls. SQC acquisition, fitting, screening, compute calibration, failures beyond contingency, independent host validation and audit storage remain outside those totals. [Reference workload](REFERENCE_WORKLOAD_QUALIFICATION.md)
