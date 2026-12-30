# PTSB-LightGBM-DAY-v1

[中文](PTSB-LightGBM-DAY-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | LightGBM |
| Model category | Machine learning |
| Parameters | — |
| Tasks | D+7, D+40 |
| Covariates | None |
| Training method | Per-issue-date fitting |
| Key configuration | 300 trees · depth 8 · full historical input |
| Implementation library | lightgbm 3.3.5 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-LightGBM-DAY-v1.json](../configs/PTSB-LightGBM-DAY-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| D+7 | 18 | 90.23% | 806.46 | 1357.07 | 10,000 kWh | 89.34% | 2026-12-04 |
| D+40 | 15 | 88.72% | 939.69 | 1520.33 | 10,000 kWh | 87.69% | 2026-12-04 |
