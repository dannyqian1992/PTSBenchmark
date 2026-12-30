# PTSB-Chronos-2-Cov-T96-v1

[中文](PTSB-Chronos-2-Cov-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Chronos-2-Cov |
| Model category | Time series foundation model |
| Parameters | 120M |
| Tasks | T+96 |
| Covariates | Observed weather |
| Weather features | Average, maximum, and minimum temperature; humidity; rainfall; wind speed |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 8,192 input points used |
| Official weights | [huggingface.co/amazon/chronos-2](https://huggingface.co/amazon/chronos-2/tree/29ec3766d36d6f73f0696f85560a422f50e8498c) |
| Weight revision | `29ec3766d36d6f73f0696f85560a422f50e8498c` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-Chronos-2-Cov-T96-v1.json](../configs/PTSB-Chronos-2-Cov-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 3 | 97.42% | 95.43 | 163.55 | MW | 97.53% | 2026-12-10 |
