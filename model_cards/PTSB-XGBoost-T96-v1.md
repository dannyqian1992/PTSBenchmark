# PTSB-XGBoost-T96-v1

[中文](PTSB-XGBoost-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | XGBoost |
| Model category | Machine learning |
| Parameters | — |
| Tasks | T+96 |
| Covariates | None |
| Training method | Per-issue-date fitting |
| Key configuration | 300 trees · depth 8 · full historical input (365 days × 96 points) |
| Implementation library | xgboost 3.0.5 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-XGBoost-T96-v1.json](../configs/PTSB-XGBoost-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 20 | 96.26% | 143.11 | 239.93 | MW | 96.31% | 2026-12-10 |
