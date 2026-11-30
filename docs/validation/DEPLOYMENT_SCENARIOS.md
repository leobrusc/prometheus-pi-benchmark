# Deployment scenarios

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

All scenario limits are PROPOSED and conditional on the target hardware and workload. Recall floors and sustained throughput requirements remain open. A missing required limit or invalid bound yields INDETERMINATE.

| Scenario | FPR ceiling | Warm P95 E2E | Peak resident | Serialized assets | Workload |
| --- | ---: | ---: | ---: | ---: | --- |
| Interactive | 1% | 10 ms | 256 MiB | 50 MiB | CPU batch 1, length-stratified |
| Resource-constrained | 1% | 5 ms | 128 MiB | 10 MiB | CPU batch 1 sensitivity |
| Throughput-oriented | 0.5% | 50 ms | 512 MiB | 100 MiB | CPU batch-1 latency and separate batch-32 throughput |
| Stringent false alarms | 0.1% | 50 ms | 512 MiB | 100 MiB | CPU batch 1; independent benign sample gate |

Freeze reference workload, confidence family, positive recall floor, runtime and measurement scope before verification. [Config](../../configs/deployment_constraints.yaml)
