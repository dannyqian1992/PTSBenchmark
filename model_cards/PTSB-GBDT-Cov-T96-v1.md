# PTSB-GBDT-Cov-T96-v1

[中文](PTSB-GBDT-Cov-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | GBDT-Cov |
| Model category | Machine learning |
| Parameters | — |
| Tasks | T+96 |
| Covariates | Observed weather |
| Weather features | Average, maximum, and minimum temperature; humidity; rainfall; wind speed |
| Training method | Per-issue-date fitting |
| Key configuration | 200 trees · depth 5 · full historical input (365 days × 96 points) |
| Implementation library | scikit-learn 1.7.2 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-GBDT-Cov-T96-v1.json](../configs/PTSB-GBDT-Cov-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 14 | 96.88% | 116.29 | 190.39 | MW | 96.95% | 2026-12-11 |
