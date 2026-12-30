# PTSB-ARIMA-DAY-v1

[中文](PTSB-ARIMA-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | ARIMA |
| Model category | Statistical model |
| Parameters | — |
| Tasks | D+7, D+40, T+96 |
| Covariates | None |
| Training method | Per-issue-date fitting |
| Key configuration | Fixed order (2,1,2) · full historical input |
| Implementation library | statsmodels 0.14.6 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-ARIMA-DAY-v1.json](../configs/PTSB-ARIMA-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 9 | 94.81% | 410.60 | 692.61 | 10,000 kWh | 94.66% | 2026-12-09 |
| D+40 | 8 | 90.47% | 744.11 | 1259.36 | 10,000 kWh | 89.99% | 2026-12-04 |
| T+96 | 22 | 95.68% | 167.26 | 271.63 | MW | 95.63% | 2026-12-11 |
