# Experimental budget

The historical scenarios used 30 s warm-up, 120 s measurement, 15 s cooldown and 15 s startup/drain, then 20% contingency. Serial time = sessions × 180 s × 1.2 / 3600. This reproduces 72 → 4.32 h, 384 → 23.04 h and 1,200 → 72 h. Three core-equivalents were a reservation assumption. None of these hours were approved. [Historical model](../../validation/COMPUTATIONAL_BUDGET_ESTIMATION.md)

| Proposed tier | Composition | Sessions | Reserved wall h |
| --- | --- | ---: | ---: |
| Minimal planning case | 2 detectors × 1 budget × 2 regimes × 3 rates × 12 blocks | 144 | 8.64 |
| Intermediate | 2 × 1 × 2 × 5 × 20 | 400 | 24 |
| Expanded | Intermediate plus 2 × 1 additional profile × 2 × 3 × 15 exploratory blocks | 580 | 34.80 |

These are schedule scenarios. Failed attempts draw on contingency and remain logged. Account separately for qualification, pilot, acquisition, fitting and adjudication, if authorized. Estimate charged CPU from service and driver counters separately, and storage from arrival count, event size and telemetry. Reassess session duration for burst recovery and drift, initialization and failure overhead in a future real-service pilot, then approve precision, resource reservation and a stop budget before locked sessions. Historical synthetic timings do not underpin a power claim.
