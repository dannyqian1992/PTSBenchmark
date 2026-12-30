# PTSB-LightGBM-Cov-T96-v1

[中文](PTSB-LightGBM-Cov-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | LightGBM-Cov |
| Model category | Machine learning |
| Parameters | — |
| Tasks | T+96 |
| Covariates | Observed weather |
| Weather features | Average, maximum, and minimum temperature; humidity; rainfall; wind speed |
| Training method | Per-issue-date fitting |
| Key configuration | 300 trees · depth 8 · full historical input (365 days × 96 points) |
| Implementation library | lightgbm 3.3.5 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-LightGBM-Cov-T96-v1.json](../configs/PTSB-LightGBM-Cov-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 15 | 96.84% | 117.47 | 193.17 | MW | 96.92% | 2026-12-11 |
