# PTSB-TimesFM-3.0-Cov-DAY-v1

[中文](PTSB-TimesFM-3.0-Cov-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | TimesFM-3.0-Cov |
| Model category | Time series foundation model |
| Parameters | 330M |
| Tasks | D+7, D+40 |
| Covariates | Observed weather |
| Weather features | Maximum, minimum, and average temperature |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 365 daily input values |
| Official weights | [huggingface.co/google/timesfm-3.0-pytorch](https://huggingface.co/google/timesfm-3.0-pytorch/tree/297aa8f81ab7e152fa70c00de64e2da596d50572) |
| Weight revision | `297aa8f81ab7e152fa70c00de64e2da596d50572` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-TimesFM-3.0-Cov-DAY-v1.json](../configs/PTSB-TimesFM-3.0-Cov-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 2 | 96.25% | 277.21 | 477.60 | 10,000 kWh | 96.30% | 2026-12-08 |
| D+40 | 2 | 93.08% | 502.11 | 891.72 | 10,000 kWh | 92.91% | 2026-12-08 |
