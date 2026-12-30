# PTSB-XGBoost-Cov-DAY-v1

[中文](PTSB-XGBoost-Cov-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | XGBoost-Cov |
| Model category | Machine learning |
| Parameters | — |
| Tasks | D+7, D+40 |
| Covariates | Observed weather |
| Weather features | Maximum, minimum, and average temperature |
| Training method | Per-issue-date fitting |
| Key configuration | 300 trees · depth 8 · full historical input |
| Implementation library | xgboost 3.0.5 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-XGBoost-Cov-DAY-v1.json](../configs/PTSB-XGBoost-Cov-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 16 | 91.13% | 716.09 | 1248.16 | 10,000 kWh | 90.44% | 2026-12-08 |
| D+40 | 12 | 90.02% | 812.29 | 1349.99 | 10,000 kWh | 89.24% | 2026-12-08 |
