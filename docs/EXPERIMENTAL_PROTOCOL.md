# Experimental protocol

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

## Design and freeze
Curate test groups before fitting. Split development into group CV selection and disjoint calibration. Pair classifier results on identical test inputs and use fixed workloads for profiling. Each search candidate is trained under a common split schedule. Lock hyperparameter grids, maximum trials and CPU-hours, memory and timeout caps, stopping rules and checkpoints on a signed config before evaluation. Early stop from fold-local validation, predeclare min improvement and patience, and log all failures. Select family champions by mean development-fold AP, then smallest deployable artifact on numerical ties, then stable configuration ID. Calibrate thresholds on disjoint development groups to maximize recall subject to the provisional empirical FPR ceiling of 1%. For ties prefer lower FPR then higher threshold. Include the reject-all operating point and mark degenerate outcomes. Test labels and outcomes remain sealed until configurations and thresholds are signed.

Use seed 42 for partitioning and five prespecified training seeds for sensitivity. The primary champions use seed 42; other seeds estimate training variation conditional on the same test. Randomize and counterbalance profiler order within session. Confound log includes source, length, prevalence, truncation, encoder training exposure, CPU load and choices that vary by family.

## Endpoints
Primary detection endpoint is attack recall at the frozen operating threshold, with realized benign FPR jointly reported. For imbalanced data recall and FPR expose missed attacks and false alarms independently. Secondary endpoints are confusion counts, FNR, specificity, precision, accuracy, balanced accuracy, macro F1, MCC, ROC-AUC and average precision. AP is a recall-increment-weighted precision summary, whereas trapezoidal PR area uses interpolation. Report prevalence and undefined metrics explicitly when a class or denominator is absent.

Primary computational endpoint is warm end-to-end batch-1 P95 on CPU. Secondary measures include cold start, median and P99 latency, classifier-only latency, stage times, training wall time, throughput, peak RSS, CPU utilization and deployable bytes. Record per-input truncation and profile workload coverage. Report attack-family and dataset outcomes as dependent analyses. [Profiling](COMPUTATIONAL_PROFILING_PROTOCOL.md) · [Statistics](STATISTICAL_ANALYSIS_PLAN.md) · [Configuration](../configs/experimental_protocol.yaml)
