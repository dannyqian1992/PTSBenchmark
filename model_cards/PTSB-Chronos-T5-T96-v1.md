# PTSB-Chronos-T5-T96-v1

[中文](PTSB-Chronos-T5-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Chronos-T5 |
| Model category | Time series foundation model |
| Parameters | 200M |
| Tasks | T+96 |
| Covariates | None |
| Training method | Zero-shot inference |
| Key configuration | Public pretrained weights · 512 input points used |
| Official weights | [huggingface.co/amazon/chronos-t5-base](https://huggingface.co/amazon/chronos-t5-base/tree/ad294eaacead15db499b740ea4122266dd2a81a2) |
| Weight revision | `ad294eaacead15db499b740ea4122266dd2a81a2` |
| Weight availability | Public |
| Machine-readable configuration | [PTSB-Chronos-T5-T96-v1.json](../configs/PTSB-Chronos-T5-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 16 | 96.80% | 124.82 | 214.68 | MW | 96.86% | 2026-12-11 |
