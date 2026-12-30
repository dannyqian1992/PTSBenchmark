# PTSB-XGBoost-DAY-v1

[中文](PTSB-XGBoost-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | XGBoost |
| Model category | Machine learning |
| Parameters | — |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Per-issue-date fitting |
| Key configuration | 300 trees · depth 8 · full historical input |
| Implementation library | xgboost 3.0.5 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-XGBoost-DAY-v1.json](../configs/PTSB-XGBoost-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 21 | 89.95% | 827.56 | 1401.72 | 10,000 kWh | 89.07% | 2026-12-04 |
| D+40 | 18 | 88.52% | 956.51 | 1554.07 | 10,000 kWh | 87.50% | 2026-12-04 |
