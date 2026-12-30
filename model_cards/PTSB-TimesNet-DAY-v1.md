# PTSB-TimesNet-DAY-v1

[中文](PTSB-TimesNet-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | TimesNet |
| Model category | Deep time series network |
| Parameters | 9.7M |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Segment-based rolling training |
| Key configuration | Lightweight configuration · 96 input points used |
| Base implementation | TSLib and PTSBenchmark training adaptation |
| Upstream implementation | thuml/Time-Series-Library@4e938a1767106324dd753b2a44832bf870a0252e |
| Adaptation code snapshot ID | PTSB-TSLIB-CODE-202612-v1 |
| Code snapshot | [36909ec9ec7ca0c41746db291c868211621e5a2a9e19aca652184e86c3fb935e](../manifests/tslib-code-snapshot.json) |
| Weight manifest | [63/63](../manifests/weights/PTSB-TimesNet-DAY-v1.json) |
| Weight availability | Controlled |
| Training parameters | Adam; MSE; maximum 30 epochs; patience = 4; learning rate = 0.001; random seed = 2026 |
| Machine-readable configuration | [PTSB-TimesNet-DAY-v1.json](../configs/PTSB-TimesNet-DAY-v1.json) |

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
| D+7 | 22 | 89.19% | 855.49 | 1362.03 | 10,000 kWh | 88.20% | 2026-12-05 |
| D+40 | 21 | 87.06% | 1034.84 | 1610.70 | 10,000 kWh | 85.85% | 2026-12-05 |
