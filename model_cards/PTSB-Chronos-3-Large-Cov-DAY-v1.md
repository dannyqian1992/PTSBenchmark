# PTSB-Chronos-3-Large-Cov-DAY-v1

[中文](PTSB-Chronos-3-Large-Cov-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Chronos-3-Large-Cov |
| Model category | Time series foundation model |
| Parameters | 1.5B |
| Tasks | D+7, D+40 |
| Covariates | Observed weather |
| Weather features | Maximum, minimum, and average temperature |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 365 daily input values |
| Official weights | [huggingface.co/amazon/chronos-3-large](https://huggingface.co/amazon/chronos-3-large/tree/7145d9f8c5e26d06b13dd03a26cb3276e22be9f6) |
| Weight revision | `7145d9f8c5e26d06b13dd03a26cb3276e22be9f6` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-Chronos-3-Large-Cov-DAY-v1.json](../configs/PTSB-Chronos-3-Large-Cov-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 1 | 96.59% | 247.20 | 434.54 | 10,000 kWh | 96.70% | 2026-12-09 |
| D+40 | 1 | 93.71% | 451.45 | 844.83 | 10,000 kWh | 93.59% | 2026-12-09 |
