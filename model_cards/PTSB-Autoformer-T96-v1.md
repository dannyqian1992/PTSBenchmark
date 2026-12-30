# PTSB-Autoformer-T96-v1

[中文](PTSB-Autoformer-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Autoformer |
| Model category | Deep time series network |
| Parameters | 757K |
| Tasks | T+96 |
| Covariates | None |
| Training method | Segment-based rolling training |
| Key configuration | Lightweight configuration · 336 input points used |
| Base implementation | TSLib and PTSBenchmark training adaptation |
| Upstream implementation | thuml/Time-Series-Library@4e938a1767106324dd753b2a44832bf870a0252e |
| Adaptation code snapshot ID | PTSB-TSLIB-CODE-202612-v1 |
| Code snapshot | [36909ec9ec7ca0c41746db291c868211621e5a2a9e19aca652184e86c3fb935e](../manifests/tslib-code-snapshot.json) |
| Weight manifest | [27/27](../manifests/weights/PTSB-Autoformer-T96-v1.json) |
| Weight availability | Controlled |
| Training parameters | Adam; MSE; maximum 30 epochs; patience = 4; learning rate = 0.001; random seed = 2026 |
| Machine-readable configuration | [PTSB-Autoformer-T96-v1.json](../configs/PTSB-Autoformer-T96-v1.json) |

## Segment Artifacts

| Training data cutoff | Input points | Maximum output points | Manifest status |
| --- | ---: | ---: | --- |
| 20240101 | 336 | 96 | Verified |
| 20250101 | 336 | 96 | Verified |
| 20260101 | 336 | 96 | Verified |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 23 | 93.25% | 259.01 | 393.81 | MW | 93.28% | 2026-12-11 |
