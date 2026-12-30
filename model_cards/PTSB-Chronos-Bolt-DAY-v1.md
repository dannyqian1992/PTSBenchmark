# PTSB-Chronos-Bolt-DAY-v1

[中文](PTSB-Chronos-Bolt-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Chronos-Bolt |
| Model category | Time series foundation model |
| Parameters | 205M |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 365 daily input values |
| Official weights | [huggingface.co/amazon/chronos-bolt-base](https://huggingface.co/amazon/chronos-bolt-base/tree/5d9f166d69f47aef3401367a7b842e78fe97b121) |
| Weight revision | `5d9f166d69f47aef3401367a7b842e78fe97b121` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-Chronos-Bolt-DAY-v1.json](../configs/PTSB-Chronos-Bolt-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 8 | 94.92% | 401.75 | 669.02 | 10,000 kWh | 94.83% | 2026-12-04 |
| D+40 | 9 | 90.34% | 752.54 | 1243.87 | 10,000 kWh | 89.96% | 2026-12-04 |
