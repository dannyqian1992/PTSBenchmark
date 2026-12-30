# PTSB-Chronos-3-Large-Cov-T96-v1

[中文](PTSB-Chronos-3-Large-Cov-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Chronos-3-Large-Cov |
| Model category | Time series foundation model |
| Parameters | 1.5B |
| Tasks | T+96 |
| Covariates | Observed weather |
| Weather features | Average, maximum, and minimum temperature; humidity; rainfall; wind speed |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 32,768 input points used |
| Official weights | [huggingface.co/amazon/chronos-3-large](https://huggingface.co/amazon/chronos-3-large/tree/7145d9f8c5e26d06b13dd03a26cb3276e22be9f6) |
| Weight revision | `7145d9f8c5e26d06b13dd03a26cb3276e22be9f6` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-Chronos-3-Large-Cov-T96-v1.json](../configs/PTSB-Chronos-3-Large-Cov-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 1 | 97.93% | 73.38 | 127.27 | MW | 98.08% | 2026-12-10 |
