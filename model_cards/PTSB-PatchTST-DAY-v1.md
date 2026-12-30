# PTSB-PatchTST-DAY-v1

[中文](PTSB-PatchTST-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | PatchTST |
| Model category | Deep time series network |
| Parameters | 419K |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Segment-based rolling training |
| Key configuration | Lightweight configuration · 96 input points used |
| Base implementation | TSLib and PTSBenchmark training adaptation |
| Upstream implementation | thuml/Time-Series-Library@4e938a1767106324dd753b2a44832bf870a0252e |
| Adaptation code snapshot ID | PTSB-TSLIB-CODE-202612-v1 |
| Code snapshot | [36909ec9ec7ca0c41746db291c868211621e5a2a9e19aca652184e86c3fb935e](../manifests/tslib-code-snapshot.json) |
| Weight manifest | [63/63](../manifests/weights/PTSB-PatchTST-DAY-v1.json) |
| Weight availability | Controlled |
| Training parameters | Adam; MSE; maximum 30 epochs; patience = 4; learning rate = 0.001; random seed = 2026 |
| Machine-readable configuration | [PTSB-PatchTST-DAY-v1.json](../configs/PTSB-PatchTST-DAY-v1.json) |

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
| D+7 | 14 | 91.34% | 655.77 | 1010.18 | 10,000 kWh | 91.14% | 2026-12-05 |
| D+40 | 19 | 88.28% | 921.82 | 1483.23 | 10,000 kWh | 87.46% | 2026-12-05 |
