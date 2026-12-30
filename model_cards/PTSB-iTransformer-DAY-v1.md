# PTSB-iTransformer-DAY-v1

[中文](PTSB-iTransformer-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | iTransformer |
| Model category | Deep time series network |
| Parameters | 76K |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Segment-based rolling training |
| Key configuration | Lightweight configuration · 96 input points used |
| Base implementation | TSLib and PTSBenchmark training adaptation |
| Upstream implementation | thuml/Time-Series-Library@4e938a1767106324dd753b2a44832bf870a0252e |
| Adaptation code snapshot ID | PTSB-TSLIB-CODE-202612-v1 |
| Code snapshot | [36909ec9ec7ca0c41746db291c868211621e5a2a9e19aca652184e86c3fb935e](../manifests/tslib-code-snapshot.json) |
| Weight manifest | [63/63](../manifests/weights/PTSB-iTransformer-DAY-v1.json) |
| Weight availability | Controlled |
| Training parameters | Adam; MSE; maximum 30 epochs; patience = 4; learning rate = 0.001; random seed = 2026 |
| Machine-readable configuration | [PTSB-iTransformer-DAY-v1.json](../configs/PTSB-iTransformer-DAY-v1.json) |

## Segment Artifacts

| Training data cutoff | Input points | Maximum output points | Manifest status |
| --- | ---: | ---: | --- |
| 20200101 | 96 | 40 | Verified |
| 20210101 | 96 | 40 | Verified |
| 20220101 | 96 | 40 | Verified |
| 20230101 | 96 | 40 | Verified |
| 20240101 | 96 | 40 | Verified |
| 20250101 | 96 | 40 | Verified |
| 20260101 | 96 | 40 | Verified |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 17 | 90.98% | 694.77 | 1057.22 | 10,000 kWh | 90.64% | 2026-12-05 |
| D+40 | 20 | 87.86% | 969.06 | 1524.33 | 10,000 kWh | 86.90% | 2026-12-05 |
