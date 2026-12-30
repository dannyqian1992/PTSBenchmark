# PTSB-LightGBM-T96-v1

[中文](PTSB-LightGBM-T96-v1.zh-CN.md)

| Field | Value |
| --- | --- |
| Architecture | LightGBM |
| Model category | Machine learning |
| Parameters | — |
| Tasks | T+96 |
| Covariates | None |
| Training method | Per-issue-date fitting |
| Key configuration | 300 trees · depth 8 · full historical input (365 days × 96 points) |
| Implementation library | lightgbm 3.3.5 |
| Weight form | Fitted separately for each issue date |
| Weight availability | Controlled |
| Machine-readable configuration | [PTSB-LightGBM-T96-v1.json](../configs/PTSB-LightGBM-T96-v1.json) |

## Leaderboard Results

| Task | Rank | Accuracy | MAE | RMSE | Unit | Weighted accuracy | Evaluation date |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| T+96 | 19 | 96.44% | 135.46 | 226.40 | MW | 96.50% | 2026-12-10 |
