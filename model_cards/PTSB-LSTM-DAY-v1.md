# PTSB-LSTM-DAY-v1

[中文](PTSB-LSTM-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | LSTM |
| Model category | Deep time series network |
| Parameters | 53K |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Segment-based rolling training |
| Key configuration | Lightweight configuration · 96 input points used |
| Base implementation | PTSBenchmark custom PyTorch baseline with shared training and inference adaptation |
| Framework | PyTorch |
| Adaptation code snapshot ID | PTSB-TSLIB-CODE-202612-v1 |
| Code snapshot | [36909ec9ec7ca0c41746db291c868211621e5a2a9e19aca652184e86c3fb935e](../manifests/tslib-code-snapshot.json) |
| Weight manifest | [63/63](../manifests/weights/PTSB-LSTM-DAY-v1.json) |
| Weight availability | Controlled |
| Training parameters | Adam; MSE; maximum 30 epochs; patience = 4; learning rate = 0.001; random seed = 2026 |
| Machine-readable configuration | [PTSB-LSTM-DAY-v1.json](../configs/PTSB-LSTM-DAY-v1.json) |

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
| D+7 | 25 | 78.54% | 1999.85 | 2852.87 | 10,000 kWh | 76.54% | 2026-12-05 |
| D+40 | 25 | 78.74% | 1978.93 | 2823.29 | 10,000 kWh | 76.82% | 2026-12-05 |
