# PTSB-Chronos-2-DAY-v1

[中文](PTSB-Chronos-2-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Chronos-2 |
| Model category | Time series foundation model |
| Parameters | 120M |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 365 daily input values |
| Official weights | [huggingface.co/amazon/chronos-2](https://huggingface.co/amazon/chronos-2/tree/29ec3766d36d6f73f0696f85560a422f50e8498c) |
| Weight revision | `29ec3766d36d6f73f0696f85560a422f50e8498c` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-Chronos-2-DAY-v1.json](../configs/PTSB-Chronos-2-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 6 | 95.32% | 368.18 | 624.63 | 10,000 kWh | 95.32% | 2026-12-04 |
| D+40 | 6 | 90.97% | 706.60 | 1206.61 | 10,000 kWh | 90.56% | 2026-12-04 |
