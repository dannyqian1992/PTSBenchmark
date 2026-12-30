# PTSB-Prophet-Cov-DAY-v1

[中文](PTSB-Prophet-Cov-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Prophet-Cov |
| Model category | Statistical model |
| Parameters | — |
| Tasks | D+7, D+40 |
| Covariates | Observed weather + holidays |
| Weather features | Average, maximum, and minimum temperature; humidity; rainfall; wind speed; holidays |
| Training method | Per-issue-date fitting |
| Key configuration | Holidays + weather exogenous variables · full historical input |
| Implementation library | prophet 1.5.0 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-Prophet-Cov-DAY-v1.json](../configs/PTSB-Prophet-Cov-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 10 | 93.51% | 508.39 | 809.35 | 10,000 kWh | 93.39% | 2026-12-08 |
| D+40 | 13 | 89.64% | 810.81 | 1373.53 | 10,000 kWh | 89.35% | 2026-12-08 |
