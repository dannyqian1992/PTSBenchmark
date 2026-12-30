# December 2026 Evaluation

[中文](README.zh-CN.md)

| Field | Value |
| --- | --- |
| Benchmark version | v1.0.0 |
| Evaluation dates | 2026-12-03—2026-12-12 |
| Evaluated model versions | 49 |
| Leaderboard entries | 75 entries |
| Status | Completed |

## Day-Ahead Load Curve Forecasting (T+96)

775 issue dates; 6,975 samples and 669,600 evaluation points per model.

[Result data](t96.csv)

| Rank | Model | Parameters | Covariates | Model category | Accuracy | MAE / RMSE (MW) | Load-weighted | Evaluation date |
|:---:|:---|:---:|---|---|---:|---:|:---:|:---:|
| 1 | [Chronos-3-Large-Cov](../../model_cards/PTSB-Chronos-3-Large-Cov-T96-v1.md) | 1.5B | Observed weather | Time series foundation model | 97.93% | 73.38 / 127.27 | 98.08% | 2026-12-10 |
| 2 | [Chronos-3-Large](../../model_cards/PTSB-Chronos-3-Large-T96-v1.md) | 1.5B | None | Time series foundation model | 97.88% | 75.80 / 132.17 | 98.02% | 2026-12-10 |
| 3 | [Chronos-2-Cov](../../model_cards/PTSB-Chronos-2-Cov-T96-v1.md) | 120M | Observed weather | Time series foundation model | 97.42% | 95.43 / 163.55 | 97.53% | 2026-12-10 |
| 4 | [TimesFM-3.0-Cov](../../model_cards/PTSB-TimesFM-3.0-Cov-T96-v1.md) | 330M | Observed weather | Time series foundation model | 97.41% | 96.70 / 167.14 | 97.50% | 2026-12-12 |
| 5 | [TimesFM-3.0](../../model_cards/PTSB-TimesFM-3.0-T96-v1.md) | 330M | None | Time series foundation model | 97.21% | 106.22 / 187.65 | 97.31% | 2026-12-11 |
| 6 | [Chronos-2](../../model_cards/PTSB-Chronos-2-T96-v1.md) | 120M | None | Time series foundation model | 97.17% | 108.25 / 187.04 | 97.24% | 2026-12-11 |
| 7 | [PTSB-iTransformer-T96-v1](../../model_cards/PTSB-iTransformer-T96-v1.md) | 116K | None | Deep time series network | 97.08% | 110.11 / 179.99 | 97.21% | 2026-12-11 |
| 8 | [PTSB-TimesNet-T96-v1](../../model_cards/PTSB-TimesNet-T96-v1.md) | 9.8M | None | Deep time series network | 97.04% | 111.42 / 182.75 | 97.15% | 2026-12-10 |
| 9 | [Chronos-Bolt](../../model_cards/PTSB-Chronos-Bolt-T96-v1.md) | 205M | None | Time series foundation model | 97.03% | 113.25 / 197.86 | 97.11% | 2026-12-10 |
| 10 | [PTSB-TSMixer-T96-v1](../../model_cards/PTSB-TSMixer-T96-v1.md) | 238K | None | Deep time series network | 97.03% | 114.15 / 187.02 | 97.13% | 2026-12-10 |
| 11 | [PTSB-TiDE-T96-v1](../../model_cards/PTSB-TiDE-T96-v1.md) | 382K | None | Deep time series network | 96.97% | 116.88 / 197.89 | 97.05% | 2026-12-11 |
| 12 | [PTSB-DLinear-T96-v1](../../model_cards/PTSB-DLinear-T96-v1.md) | 129K | None | Deep time series network | 96.94% | 117.03 / 198.25 | 96.99% | 2026-12-10 |
| 13 | [PTSB-PatchTST-T96-v1](../../model_cards/PTSB-PatchTST-T96-v1.md) | 904K | None | Deep time series network | 96.94% | 115.88 / 187.29 | 97.05% | 2026-12-11 |
| 14 | [PTSB-GBDT-Cov-T96-v1](../../model_cards/PTSB-GBDT-Cov-T96-v1.md) | — | Observed weather | Machine learning | 96.88% | 116.29 / 190.39 | 96.95% | 2026-12-11 |
| 15 | [PTSB-LightGBM-Cov-T96-v1](../../model_cards/PTSB-LightGBM-Cov-T96-v1.md) | — | Observed weather | Machine learning | 96.84% | 117.47 / 193.17 | 96.92% | 2026-12-11 |
| 16 | [Chronos-T5](../../model_cards/PTSB-Chronos-T5-T96-v1.md) | 200M | None | Time series foundation model | 96.80% | 124.82 / 214.68 | 96.86% | 2026-12-11 |
| 17 | [PTSB-XGBoost-Cov-T96-v1](../../model_cards/PTSB-XGBoost-Cov-T96-v1.md) | — | Observed weather | Machine learning | 96.77% | 120.30 / 199.33 | 96.85% | 2026-12-11 |
| 18 | [PTSB-GBDT-T96-v1](../../model_cards/PTSB-GBDT-T96-v1.md) | — | None | Machine learning | 96.53% | 132.31 / 220.84 | 96.59% | 2026-12-11 |
| 19 | [PTSB-LightGBM-T96-v1](../../model_cards/PTSB-LightGBM-T96-v1.md) | — | None | Machine learning | 96.44% | 135.46 / 226.40 | 96.50% | 2026-12-10 |
| 20 | [PTSB-XGBoost-T96-v1](../../model_cards/PTSB-XGBoost-T96-v1.md) | — | None | Machine learning | 96.26% | 143.11 / 239.93 | 96.31% | 2026-12-10 |
| 21 | [PTSB-LSTM-T96-v1](../../model_cards/PTSB-LSTM-T96-v1.md) | 57K | None | Deep time series network | 95.90% | 163.14 / 256.59 | 95.85% | 2026-12-10 |
| 22 | [PTSB-ARIMA-DAY-v1](../../model_cards/PTSB-ARIMA-DAY-v1.md) | — | None | Statistical model | 95.68% | 167.26 / 271.63 | 95.63% | 2026-12-11 |
| 23 | [PTSB-Autoformer-T96-v1](../../model_cards/PTSB-Autoformer-T96-v1.md) | 757K | None | Deep time series network | 93.25% | 259.01 / 393.81 | 93.28% | 2026-12-11 |
| 24 | [PTSB-Prophet-T96-v1](../../model_cards/PTSB-Prophet-T96-v1.md) | — | None | Statistical model | 89.94% | 376.16 / 552.14 | 89.86% | 2026-12-11 |
| 25 | [PTSB-Prophet-Cov-T96-v1](../../model_cards/PTSB-Prophet-Cov-T96-v1.md) | — | Observed weather + holidays | Statistical model | 89.60% | 393.51 / 577.23 | 89.45% | 2026-12-11 |

## Week-Ahead Daily Electricity Forecasting (D+7)

2,359 issue dates; 21,231 samples and 148,617 evaluation points per model.

[Result data](d7.csv)

| Rank | Model | Parameters | Covariates | Model category | Accuracy | MAE / RMSE (10,000 kWh) | Electricity-weighted | Evaluation date |
|:---:|:---|:---:|---|---|---:|---:|:---:|:---:|
| 1 | [Chronos-3-Large-Cov](../../model_cards/PTSB-Chronos-3-Large-Cov-DAY-v1.md) | 1.5B | Observed weather | Time series foundation model | 96.59% | 247.20 / 434.54 | 96.70% | 2026-12-09 |
| 2 | [TimesFM-3.0-Cov](../../model_cards/PTSB-TimesFM-3.0-Cov-DAY-v1.md) | 330M | Observed weather | Time series foundation model | 96.25% | 277.21 / 477.60 | 96.30% | 2026-12-08 |
| 3 | [Chronos-2-Cov](../../model_cards/PTSB-Chronos-2-Cov-DAY-v1.md) | 120M | Observed weather | Time series foundation model | 95.98% | 305.12 / 507.19 | 96.00% | 2026-12-08 |
| 4 | [Chronos-3-Large](../../model_cards/PTSB-Chronos-3-Large-DAY-v1.md) | 1.5B | None | Time series foundation model | 95.48% | 354.35 / 604.20 | 95.50% | 2026-12-09 |
| 5 | [TimesFM-3.0](../../model_cards/PTSB-TimesFM-3.0-DAY-v1.md) | 330M | None | Time series foundation model | 95.37% | 364.30 / 621.55 | 95.34% | 2026-12-04 |
| 6 | [Chronos-2](../../model_cards/PTSB-Chronos-2-DAY-v1.md) | 120M | None | Time series foundation model | 95.32% | 368.18 / 624.63 | 95.32% | 2026-12-04 |
| 7 | [Chronos-T5](../../model_cards/PTSB-Chronos-T5-DAY-v1.md) | 200M | None | Time series foundation model | 95.01% | 394.86 / 665.04 | 94.95% | 2026-12-04 |
| 8 | [Chronos-Bolt](../../model_cards/PTSB-Chronos-Bolt-DAY-v1.md) | 205M | None | Time series foundation model | 94.92% | 401.75 / 669.02 | 94.83% | 2026-12-04 |
| 9 | [PTSB-ARIMA-DAY-v1](../../model_cards/PTSB-ARIMA-DAY-v1.md) | — | None | Statistical model | 94.81% | 410.60 / 692.61 | 94.66% | 2026-12-09 |
| 10 | [PTSB-Prophet-Cov-DAY-v1](../../model_cards/PTSB-Prophet-Cov-DAY-v1.md) | — | Observed weather + holidays | Statistical model | 93.51% | 508.39 / 809.35 | 93.39% | 2026-12-08 |
| 11 | [PTSB-Prophet-DAY-v1](../../model_cards/PTSB-Prophet-DAY-v1.md) | — | None | Statistical model | 93.11% | 551.04 / 882.38 | 92.95% | 2026-12-03 |
| 12 | [PTSB-LightGBM-Cov-DAY-v1](../../model_cards/PTSB-LightGBM-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 91.49% | 678.08 / 1160.59 | 90.87% | 2026-12-08 |
| 13 | [PTSB-GBDT-Cov-DAY-v1](../../model_cards/PTSB-GBDT-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 91.36% | 692.38 / 1201.59 | 90.72% | 2026-12-08 |
| 14 | [PTSB-PatchTST-DAY-v1](../../model_cards/PTSB-PatchTST-DAY-v1.md) | 419K | None | Deep time series network | 91.34% | 655.77 / 1010.18 | 91.14% | 2026-12-05 |
| 15 | [PTSB-TiDE-DAY-v1](../../model_cards/PTSB-TiDE-DAY-v1.md) | 78K | None | Deep time series network | 91.17% | 679.94 / 1074.08 | 90.81% | 2026-12-05 |
| 16 | [PTSB-XGBoost-Cov-DAY-v1](../../model_cards/PTSB-XGBoost-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 91.13% | 716.09 / 1248.16 | 90.44% | 2026-12-08 |
| 17 | [PTSB-iTransformer-DAY-v1](../../model_cards/PTSB-iTransformer-DAY-v1.md) | 76K | None | Deep time series network | 90.98% | 694.77 / 1057.22 | 90.64% | 2026-12-05 |
| 18 | [PTSB-LightGBM-DAY-v1](../../model_cards/PTSB-LightGBM-DAY-v1.md) | — | None | Machine learning | 90.23% | 806.46 / 1357.07 | 89.34% | 2026-12-04 |
| 19 | [PTSB-GBDT-DAY-v1](../../model_cards/PTSB-GBDT-DAY-v1.md) | — | None | Machine learning | 90.05% | 818.97 / 1383.54 | 89.18% | 2026-12-03 |
| 20 | [PTSB-DLinear-DAY-v1](../../model_cards/PTSB-DLinear-DAY-v1.md) | 7.8K | None | Deep time series network | 90.03% | 814.17 / 1207.04 | 89.58% | 2026-12-05 |
| 21 | [PTSB-XGBoost-DAY-v1](../../model_cards/PTSB-XGBoost-DAY-v1.md) | — | None | Machine learning | 89.95% | 827.56 / 1401.72 | 89.07% | 2026-12-04 |
| 22 | [PTSB-TimesNet-DAY-v1](../../model_cards/PTSB-TimesNet-DAY-v1.md) | 9.7M | None | Deep time series network | 89.19% | 855.49 / 1362.03 | 88.20% | 2026-12-05 |
| 23 | [PTSB-Autoformer-DAY-v1](../../model_cards/PTSB-Autoformer-DAY-v1.md) | 757K | None | Deep time series network | 88.41% | 922.82 / 1436.26 | 87.31% | 2026-12-05 |
| 24 | [PTSB-TSMixer-DAY-v1](../../model_cards/PTSB-TSMixer-DAY-v1.md) | 29K | None | Deep time series network | 86.37% | 1170.90 / 1777.69 | 85.45% | 2026-12-05 |
| 25 | [PTSB-LSTM-DAY-v1](../../model_cards/PTSB-LSTM-DAY-v1.md) | 53K | None | Deep time series network | 78.54% | 1999.85 / 2852.87 | 76.54% | 2026-12-05 |

## Month-Ahead Daily Electricity Forecasting (D+40)

2,326 issue dates; 20,934 samples and 837,360 evaluation points per model.

[Result data](d40.csv)

| Rank | Model | Parameters | Covariates | Model category | Accuracy | MAE / RMSE (10,000 kWh) | Electricity-weighted | Evaluation date |
|:---:|:---|:---:|---|---|---:|---:|:---:|:---:|
| 1 | [Chronos-3-Large-Cov](../../model_cards/PTSB-Chronos-3-Large-Cov-DAY-v1.md) | 1.5B | Observed weather | Time series foundation model | 93.71% | 451.45 / 844.83 | 93.59% | 2026-12-09 |
| 2 | [TimesFM-3.0-Cov](../../model_cards/PTSB-TimesFM-3.0-Cov-DAY-v1.md) | 330M | Observed weather | Time series foundation model | 93.08% | 502.11 / 891.72 | 92.91% | 2026-12-08 |
| 3 | [Chronos-2-Cov](../../model_cards/PTSB-Chronos-2-Cov-DAY-v1.md) | 120M | Observed weather | Time series foundation model | 92.77% | 529.75 / 922.43 | 92.60% | 2026-12-08 |
| 4 | [Chronos-3-Large](../../model_cards/PTSB-Chronos-3-Large-DAY-v1.md) | 1.5B | None | Time series foundation model | 91.95% | 610.87 / 1037.32 | 91.78% | 2026-12-09 |
| 5 | [TimesFM-3.0](../../model_cards/PTSB-TimesFM-3.0-DAY-v1.md) | 330M | None | Time series foundation model | 91.82% | 634.89 / 1061.41 | 91.50% | 2026-12-04 |
| 6 | [Chronos-2](../../model_cards/PTSB-Chronos-2-DAY-v1.md) | 120M | None | Time series foundation model | 90.97% | 706.60 / 1206.61 | 90.56% | 2026-12-04 |
| 7 | [Chronos-T5](../../model_cards/PTSB-Chronos-T5-DAY-v1.md) | 200M | None | Time series foundation model | 90.49% | 747.17 / 1234.63 | 90.06% | 2026-12-04 |
| 8 | [PTSB-ARIMA-DAY-v1](../../model_cards/PTSB-ARIMA-DAY-v1.md) | — | None | Statistical model | 90.47% | 744.11 / 1259.36 | 89.99% | 2026-12-04 |
| 9 | [Chronos-Bolt](../../model_cards/PTSB-Chronos-Bolt-DAY-v1.md) | 205M | None | Time series foundation model | 90.34% | 752.54 / 1243.87 | 89.96% | 2026-12-04 |
| 10 | [PTSB-LightGBM-Cov-DAY-v1](../../model_cards/PTSB-LightGBM-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 90.16% | 791.17 / 1293.95 | 89.46% | 2026-12-08 |
| 11 | [PTSB-GBDT-Cov-DAY-v1](../../model_cards/PTSB-GBDT-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 90.15% | 795.07 / 1314.30 | 89.45% | 2026-12-08 |
| 12 | [PTSB-XGBoost-Cov-DAY-v1](../../model_cards/PTSB-XGBoost-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 90.02% | 812.29 / 1349.99 | 89.24% | 2026-12-08 |
| 13 | [PTSB-Prophet-Cov-DAY-v1](../../model_cards/PTSB-Prophet-Cov-DAY-v1.md) | — | Observed weather + holidays | Statistical model | 89.64% | 810.81 / 1373.53 | 89.35% | 2026-12-08 |
| 14 | [PTSB-Prophet-DAY-v1](../../model_cards/PTSB-Prophet-DAY-v1.md) | — | None | Statistical model | 88.96% | 875.03 / 1458.20 | 88.62% | 2026-12-03 |
| 15 | [PTSB-LightGBM-DAY-v1](../../model_cards/PTSB-LightGBM-DAY-v1.md) | — | None | Machine learning | 88.72% | 939.69 / 1520.33 | 87.69% | 2026-12-04 |
| 16 | [PTSB-TiDE-DAY-v1](../../model_cards/PTSB-TiDE-DAY-v1.md) | 78K | None | Deep time series network | 88.62% | 891.29 / 1417.46 | 87.90% | 2026-12-05 |
| 17 | [PTSB-GBDT-DAY-v1](../../model_cards/PTSB-GBDT-DAY-v1.md) | — | None | Machine learning | 88.60% | 949.75 / 1534.32 | 87.59% | 2026-12-04 |
| 18 | [PTSB-XGBoost-DAY-v1](../../model_cards/PTSB-XGBoost-DAY-v1.md) | — | None | Machine learning | 88.52% | 956.51 / 1554.07 | 87.50% | 2026-12-04 |
| 19 | [PTSB-PatchTST-DAY-v1](../../model_cards/PTSB-PatchTST-DAY-v1.md) | 419K | None | Deep time series network | 88.28% | 921.82 / 1483.23 | 87.46% | 2026-12-05 |
| 20 | [PTSB-iTransformer-DAY-v1](../../model_cards/PTSB-iTransformer-DAY-v1.md) | 76K | None | Deep time series network | 87.86% | 969.06 / 1524.33 | 86.90% | 2026-12-05 |
| 21 | [PTSB-TimesNet-DAY-v1](../../model_cards/PTSB-TimesNet-DAY-v1.md) | 9.7M | None | Deep time series network | 87.06% | 1034.84 / 1610.70 | 85.85% | 2026-12-05 |
| 22 | [PTSB-Autoformer-DAY-v1](../../model_cards/PTSB-Autoformer-DAY-v1.md) | 757K | None | Deep time series network | 86.52% | 1103.41 / 1692.91 | 85.14% | 2026-12-05 |
| 23 | [PTSB-DLinear-DAY-v1](../../model_cards/PTSB-DLinear-DAY-v1.md) | 7.8K | None | Deep time series network | 85.53% | 1274.85 / 1903.36 | 84.38% | 2026-12-05 |
| 24 | [PTSB-TSMixer-DAY-v1](../../model_cards/PTSB-TSMixer-DAY-v1.md) | 29K | None | Deep time series network | 83.00% | 1501.06 / 2239.36 | 81.78% | 2026-12-05 |
| 25 | [PTSB-LSTM-DAY-v1](../../model_cards/PTSB-LSTM-DAY-v1.md) | 53K | None | Deep time series network | 78.74% | 1978.93 / 2823.29 | 76.82% | 2026-12-05 |
