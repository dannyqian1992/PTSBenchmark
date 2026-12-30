# PTSB-LightGBM-Cov-DAY-v1

[中文](PTSB-LightGBM-Cov-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | LightGBM-Cov |
| Model category | Machine learning |
| Parameters | — |
| Tasks | D+7, D+40 |
| Covariates | Observed weather |
| Weather features | Maximum, minimum, and average temperature |
| Training method | Per-issue-date fitting |
| Key configuration | 300 trees · depth 8 · full historical input |
| Implementation library | lightgbm 3.3.5 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-LightGBM-Cov-DAY-v1.json](../configs/PTSB-LightGBM-Cov-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 12 | 91.49% | 678.08 | 1160.59 | 10,000 kWh | 90.87% | 2026-12-08 |
| D+40 | 10 | 90.16% | 791.17 | 1293.95 | 10,000 kWh | 89.46% | 2026-12-08 |
