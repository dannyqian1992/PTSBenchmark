# PTSB-GBDT-T96-v1

[中文](PTSB-GBDT-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | GBDT |
| Model category | Machine learning |
| Parameters | — |
| Tasks | T+96 |
| Covariates | None |
| Training method | Per-issue-date fitting |
| Key configuration | 200 trees · depth 5 · full historical input (365 days × 96 points) |
| Implementation library | scikit-learn 1.7.2 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-GBDT-T96-v1.json](../configs/PTSB-GBDT-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 18 | 96.53% | 132.31 | 220.84 | MW | 96.59% | 2026-12-11 |
