# PTSB-TimesFM-3.0-Cov-T96-v1

[中文](PTSB-TimesFM-3.0-Cov-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | TimesFM-3.0-Cov |
| Model category | Time series foundation model |
| Parameters | 330M |
| Tasks | T+96 |
| Covariates | Observed weather |
| Weather features | Average, maximum, and minimum temperature; humidity; rainfall; wind speed |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 2,048 input points used |
| Official weights | [huggingface.co/google/timesfm-3.0-pytorch](https://huggingface.co/google/timesfm-3.0-pytorch/tree/297aa8f81ab7e152fa70c00de64e2da596d50572) |
| Weight revision | `297aa8f81ab7e152fa70c00de64e2da596d50572` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-TimesFM-3.0-Cov-T96-v1.json](../configs/PTSB-TimesFM-3.0-Cov-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 4 | 97.41% | 96.70 | 167.14 | MW | 97.50% | 2026-12-12 |
