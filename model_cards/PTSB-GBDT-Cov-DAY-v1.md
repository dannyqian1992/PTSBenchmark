# PTSB-GBDT-Cov-DAY-v1

[中文](PTSB-GBDT-Cov-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | GBDT-Cov |
| Model category | Machine learning |
| Parameters | — |
| Tasks | D+7, D+40 |
| Covariates | Observed weather |
| Weather features | Maximum, minimum, and average temperature |
| Training method | Per-issue-date fitting |
| Key configuration | 200 trees · depth 5 · full historical input |
| Implementation library | scikit-learn 1.7.2 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-GBDT-Cov-DAY-v1.json](../configs/PTSB-GBDT-Cov-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 13 | 91.36% | 692.38 | 1201.59 | 10,000 kWh | 90.72% | 2026-12-08 |
| D+40 | 11 | 90.15% | 795.07 | 1314.30 | 10,000 kWh | 89.45% | 2026-12-08 |
