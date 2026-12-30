# PTSB-TSMixer-T96-v1

[中文](PTSB-TSMixer-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | TSMixer |
| Model category | Deep time series network |
| Parameters | 238K |
| Tasks | T+96 |
| Covariates | None |
| Training method | Segment-based rolling training |
| Key configuration | Lightweight configuration · 672 input points used |
| Base implementation | TSLib and PTSBenchmark training adaptation |
| Upstream implementation | thuml/Time-Series-Library@4e938a1767106324dd753b2a44832bf870a0252e |
| Adaptation code snapshot ID | PTSB-TSLIB-CODE-202612-v1 |
| Code snapshot | [36909ec9ec7ca0c41746db291c868211621e5a2a9e19aca652184e86c3fb935e](../manifests/tslib-code-snapshot.json) |
| Weight manifest | [27/27](../manifests/weights/PTSB-TSMixer-T96-v1.json) |
| Weight availability | Controlled |
| Training parameters | Adam; MSE; maximum 30 epochs; patience = 4; learning rate = 0.001; random seed = 2026 |
| Machine-readable configuration | [PTSB-TSMixer-T96-v1.json](../configs/PTSB-TSMixer-T96-v1.json) |

## Segment Artifacts

| Training data cutoff | Input points | Maximum output points | Manifest status |
| --- | ---: | ---: | --- |
| 20240101 | 672 | 96 | Verified |
| 20250101 | 672 | 96 | Verified |
| 20260101 | 672 | 96 | Verified |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 10 | 97.03% | 114.15 | 187.02 | MW | 97.13% | 2026-12-10 |
