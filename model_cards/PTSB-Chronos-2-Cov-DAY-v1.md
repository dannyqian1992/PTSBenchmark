# PTSB-Chronos-2-Cov-DAY-v1

[中文](PTSB-Chronos-2-Cov-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Chronos-2-Cov |
| Model category | Time series foundation model |
| Parameters | 120M |
| Tasks | D+7, D+40 |
| Covariates | Observed weather |
| Weather features | Maximum, minimum, and average temperature |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 365 daily input values |
| Official weights | [huggingface.co/amazon/chronos-2](https://huggingface.co/amazon/chronos-2/tree/29ec3766d36d6f73f0696f85560a422f50e8498c) |
| Weight revision | `29ec3766d36d6f73f0696f85560a422f50e8498c` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-Chronos-2-Cov-DAY-v1.json](../configs/PTSB-Chronos-2-Cov-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 3 | 95.98% | 305.12 | 507.19 | 10,000 kWh | 96.00% | 2026-12-08 |
| D+40 | 3 | 92.77% | 529.75 | 922.43 | 10,000 kWh | 92.60% | 2026-12-08 |
