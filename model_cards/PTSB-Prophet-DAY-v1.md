# PTSB-Prophet-DAY-v1

[中文](PTSB-Prophet-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | Prophet |
| Model category | Statistical model |
| Parameters | — |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Per-issue-date fitting |
| Key configuration | Yearly/weekly/daily seasonality · full historical input |
| Implementation library | prophet 1.5.0 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-Prophet-DAY-v1.json](../configs/PTSB-Prophet-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 11 | 93.11% | 551.04 | 882.38 | 10,000 kWh | 92.95% | 2026-12-03 |
| D+40 | 14 | 88.96% | 875.03 | 1458.20 | 10,000 kWh | 88.62% | 2026-12-03 |
