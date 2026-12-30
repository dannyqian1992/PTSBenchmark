# PTSB-XGBoost-Cov-T96-v1

[中文](PTSB-XGBoost-Cov-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | XGBoost-Cov |
| Model category | Machine learning |
| Parameters | — |
| Tasks | T+96 |
| Covariates | Observed weather |
| Weather features | Average, maximum, and minimum temperature; humidity; rainfall; wind speed |
| Training method | Per-issue-date fitting |
| Key configuration | 300 trees · depth 8 · full historical input (365 days × 96 points) |
| Implementation library | xgboost 3.0.5 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-XGBoost-Cov-T96-v1.json](../configs/PTSB-XGBoost-Cov-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 17 | 96.77% | 120.30 | 199.33 | MW | 96.85% | 2026-12-11 |
