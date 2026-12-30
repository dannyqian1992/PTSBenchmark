# PTSB-Prophet-Cov-T96-v1

[中文](PTSB-Prophet-Cov-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Prophet-Cov |
| Model category | Statistical model |
| Parameters | — |
| Tasks | T+96 |
| Covariates | Observed weather + holidays |
| Weather features | Average, maximum, and minimum temperature; humidity; rainfall; wind speed; holidays |
| Training method | Per-issue-date fitting |
| Key configuration | Holidays + weather exogenous variables · full historical input (365 days × 96 points) |
| Implementation library | prophet 1.5.0 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-Prophet-Cov-T96-v1.json](../configs/PTSB-Prophet-Cov-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 25 | 89.60% | 393.51 | 577.23 | MW | 89.45% | 2026-12-11 |
