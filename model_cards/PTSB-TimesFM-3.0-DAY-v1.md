# PTSB-TimesFM-3.0-DAY-v1

[中文](PTSB-TimesFM-3.0-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | TimesFM-3.0 |
| Model category | Time series foundation model |
| Parameters | 330M |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 365 daily input values |
| Official weights | [huggingface.co/google/timesfm-3.0-pytorch](https://huggingface.co/google/timesfm-3.0-pytorch/tree/297aa8f81ab7e152fa70c00de64e2da596d50572) |
| Weight revision | `297aa8f81ab7e152fa70c00de64e2da596d50572` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-TimesFM-3.0-DAY-v1.json](../configs/PTSB-TimesFM-3.0-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 5 | 95.37% | 364.30 | 621.55 | 10,000 kWh | 95.34% | 2026-12-04 |
| D+40 | 5 | 91.82% | 634.89 | 1061.41 | 10,000 kWh | 91.50% | 2026-12-04 |
