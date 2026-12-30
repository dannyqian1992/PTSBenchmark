# PTSB-Prophet-T96-v1

[中文](PTSB-Prophet-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Prophet |
| Model category | Statistical model |
| Parameters | — |
| Tasks | T+96 |
| Covariates | None |
| Training method | Per-issue-date fitting |
| Key configuration | Yearly/weekly/daily seasonality · full historical input (365 days × 96 points) |
| Implementation library | prophet 1.5.0 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-Prophet-T96-v1.json](../configs/PTSB-Prophet-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 24 | 89.94% | 376.16 | 552.14 | MW | 89.86% | 2026-12-11 |
