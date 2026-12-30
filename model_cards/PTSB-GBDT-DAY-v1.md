# PTSB-GBDT-DAY-v1

[中文](PTSB-GBDT-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | GBDT |
| Model category | Machine learning |
| Parameters | — |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Per-issue-date fitting |
| Key configuration | 200 trees · depth 5 · full historical input |
| Implementation library | scikit-learn 1.7.2 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-GBDT-DAY-v1.json](../configs/PTSB-GBDT-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 19 | 90.05% | 818.97 | 1383.54 | 10,000 kWh | 89.18% | 2026-12-03 |
| D+40 | 17 | 88.60% | 949.75 | 1534.32 | 10,000 kWh | 87.59% | 2026-12-04 |
