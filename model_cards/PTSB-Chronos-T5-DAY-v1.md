# PTSB-Chronos-T5-DAY-v1

[中文](PTSB-Chronos-T5-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Chronos-T5 |
| Model category | Time series foundation model |
| Parameters | 200M |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 365 daily input values |
| Official weights | [huggingface.co/amazon/chronos-t5-base](https://huggingface.co/amazon/chronos-t5-base/tree/ad294eaacead15db499b740ea4122266dd2a81a2) |
| Weight revision | `ad294eaacead15db499b740ea4122266dd2a81a2` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-Chronos-T5-DAY-v1.json](../configs/PTSB-Chronos-T5-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 7 | 95.01% | 394.86 | 665.04 | 10,000 kWh | 94.95% | 2026-12-04 |
| D+40 | 7 | 90.49% | 747.17 | 1234.63 | 10,000 kWh | 90.06% | 2026-12-04 |
