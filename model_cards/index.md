# Model Version Index

[中文](index.zh-CN.md)

A model card is the structured record of a specific model evaluation version, documenting its implementation, configuration, artifacts, and corresponding leaderboard results. Each leaderboard entry is linked to a model card through its evaluation version identifier. One model card may contain results for multiple tasks.

| Evaluation version | Model category | Tasks | Covariates | Training method |
|---|---|---|---|---|
| [PTSB-Chronos-2-Cov-T96-v1](PTSB-Chronos-2-Cov-T96-v1.md) | Time series foundation model | T+96 | Observed weather | Zero-shot inference |
| [PTSB-Chronos-2-T96-v1](PTSB-Chronos-2-T96-v1.md) | Time series foundation model | T+96 | None | Zero-shot inference |
| [PTSB-Chronos-3-Large-Cov-T96-v1](PTSB-Chronos-3-Large-Cov-T96-v1.md) | Time series foundation model | T+96 | Observed weather | Zero-shot inference |
| [PTSB-Chronos-3-Large-T96-v1](PTSB-Chronos-3-Large-T96-v1.md) | Time series foundation model | T+96 | None | Zero-shot inference |
| [PTSB-Chronos-Bolt-T96-v1](PTSB-Chronos-Bolt-T96-v1.md) | Time series foundation model | T+96 | None | Zero-shot inference |
| [PTSB-Chronos-T5-T96-v1](PTSB-Chronos-T5-T96-v1.md) | Time series foundation model | T+96 | None | Zero-shot inference |
| [PTSB-TimesFM-3.0-Cov-T96-v1](PTSB-TimesFM-3.0-Cov-T96-v1.md) | Time series foundation model | T+96 | Observed weather | Zero-shot inference |
| [PTSB-TimesFM-3.0-T96-v1](PTSB-TimesFM-3.0-T96-v1.md) | Time series foundation model | T+96 | None | Zero-shot inference |
| [PTSB-GBDT-Cov-T96-v1](PTSB-GBDT-Cov-T96-v1.md) | Machine learning | T+96 | Observed weather | Per-issue-date fitting |
| [PTSB-GBDT-T96-v1](PTSB-GBDT-T96-v1.md) | Machine learning | T+96 | None | Per-issue-date fitting |
| [PTSB-LightGBM-Cov-T96-v1](PTSB-LightGBM-Cov-T96-v1.md) | Machine learning | T+96 | Observed weather | Per-issue-date fitting |
| [PTSB-LightGBM-T96-v1](PTSB-LightGBM-T96-v1.md) | Machine learning | T+96 | None | Per-issue-date fitting |
| [PTSB-XGBoost-Cov-T96-v1](PTSB-XGBoost-Cov-T96-v1.md) | Machine learning | T+96 | Observed weather | Per-issue-date fitting |
| [PTSB-XGBoost-T96-v1](PTSB-XGBoost-T96-v1.md) | Machine learning | T+96 | None | Per-issue-date fitting |
| [PTSB-Autoformer-T96-v1](PTSB-Autoformer-T96-v1.md) | Deep time series network | T+96 | None | Segment-based rolling training |
| [PTSB-DLinear-T96-v1](PTSB-DLinear-T96-v1.md) | Deep time series network | T+96 | None | Segment-based rolling training |
| [PTSB-LSTM-T96-v1](PTSB-LSTM-T96-v1.md) | Deep time series network | T+96 | None | Segment-based rolling training |
| [PTSB-PatchTST-T96-v1](PTSB-PatchTST-T96-v1.md) | Deep time series network | T+96 | None | Segment-based rolling training |
| [PTSB-TSMixer-T96-v1](PTSB-TSMixer-T96-v1.md) | Deep time series network | T+96 | None | Segment-based rolling training |
| [PTSB-TiDE-T96-v1](PTSB-TiDE-T96-v1.md) | Deep time series network | T+96 | None | Segment-based rolling training |
| [PTSB-TimesNet-T96-v1](PTSB-TimesNet-T96-v1.md) | Deep time series network | T+96 | None | Segment-based rolling training |
| [PTSB-iTransformer-T96-v1](PTSB-iTransformer-T96-v1.md) | Deep time series network | T+96 | None | Segment-based rolling training |
| [PTSB-Prophet-Cov-T96-v1](PTSB-Prophet-Cov-T96-v1.md) | Statistical model | T+96 | Observed weather + holidays | Per-issue-date fitting |
| [PTSB-Prophet-T96-v1](PTSB-Prophet-T96-v1.md) | Statistical model | T+96 | None | Per-issue-date fitting |
| [PTSB-Chronos-2-Cov-DAY-v1](PTSB-Chronos-2-Cov-DAY-v1.md) | Time series foundation model | D+7, D+40 | Observed weather | Zero-shot inference |
| [PTSB-Chronos-2-DAY-v1](PTSB-Chronos-2-DAY-v1.md) | Time series foundation model | D+7, D+40 | None | Zero-shot inference |
| [PTSB-Chronos-3-Large-Cov-DAY-v1](PTSB-Chronos-3-Large-Cov-DAY-v1.md) | Time series foundation model | D+7, D+40 | Observed weather | Zero-shot inference |
| [PTSB-Chronos-3-Large-DAY-v1](PTSB-Chronos-3-Large-DAY-v1.md) | Time series foundation model | D+7, D+40 | None | Zero-shot inference |
| [PTSB-Chronos-Bolt-DAY-v1](PTSB-Chronos-Bolt-DAY-v1.md) | Time series foundation model | D+7, D+40 | None | Zero-shot inference |
| [PTSB-Chronos-T5-DAY-v1](PTSB-Chronos-T5-DAY-v1.md) | Time series foundation model | D+7, D+40 | None | Zero-shot inference |
| [PTSB-TimesFM-3.0-Cov-DAY-v1](PTSB-TimesFM-3.0-Cov-DAY-v1.md) | Time series foundation model | D+7, D+40 | Observed weather | Zero-shot inference |
| [PTSB-TimesFM-3.0-DAY-v1](PTSB-TimesFM-3.0-DAY-v1.md) | Time series foundation model | D+7, D+40 | None | Zero-shot inference |
| [PTSB-GBDT-Cov-DAY-v1](PTSB-GBDT-Cov-DAY-v1.md) | Machine learning | D+7, D+40 | Observed weather | Per-issue-date fitting |
| [PTSB-GBDT-DAY-v1](PTSB-GBDT-DAY-v1.md) | Machine learning | D+7, D+40 | None | Per-issue-date fitting |
| [PTSB-LightGBM-Cov-DAY-v1](PTSB-LightGBM-Cov-DAY-v1.md) | Machine learning | D+7, D+40 | Observed weather | Per-issue-date fitting |
| [PTSB-LightGBM-DAY-v1](PTSB-LightGBM-DAY-v1.md) | Machine learning | D+7, D+40 | None | Per-issue-date fitting |
| [PTSB-XGBoost-Cov-DAY-v1](PTSB-XGBoost-Cov-DAY-v1.md) | Machine learning | D+7, D+40 | Observed weather | Per-issue-date fitting |
| [PTSB-XGBoost-DAY-v1](PTSB-XGBoost-DAY-v1.md) | Machine learning | D+7, D+40 | None | Per-issue-date fitting |
| [PTSB-Autoformer-DAY-v1](PTSB-Autoformer-DAY-v1.md) | Deep time series network | D+7, D+40 | None | Segment-based rolling training |
| [PTSB-DLinear-DAY-v1](PTSB-DLinear-DAY-v1.md) | Deep time series network | D+7, D+40 | None | Segment-based rolling training |
| [PTSB-LSTM-DAY-v1](PTSB-LSTM-DAY-v1.md) | Deep time series network | D+7, D+40 | None | Segment-based rolling training |
| [PTSB-PatchTST-DAY-v1](PTSB-PatchTST-DAY-v1.md) | Deep time series network | D+7, D+40 | None | Segment-based rolling training |
| [PTSB-TSMixer-DAY-v1](PTSB-TSMixer-DAY-v1.md) | Deep time series network | D+7, D+40 | None | Segment-based rolling training |
| [PTSB-TiDE-DAY-v1](PTSB-TiDE-DAY-v1.md) | Deep time series network | D+7, D+40 | None | Segment-based rolling training |
| [PTSB-TimesNet-DAY-v1](PTSB-TimesNet-DAY-v1.md) | Deep time series network | D+7, D+40 | None | Segment-based rolling training |
| [PTSB-iTransformer-DAY-v1](PTSB-iTransformer-DAY-v1.md) | Deep time series network | D+7, D+40 | None | Segment-based rolling training |
| [PTSB-ARIMA-DAY-v1](PTSB-ARIMA-DAY-v1.md) | Statistical model | D+7, D+40, T+96 | None | Per-issue-date fitting |
| [PTSB-Prophet-Cov-DAY-v1](PTSB-Prophet-Cov-DAY-v1.md) | Statistical model | D+7, D+40 | Observed weather + holidays | Per-issue-date fitting |
| [PTSB-Prophet-DAY-v1](PTSB-Prophet-DAY-v1.md) | Statistical model | D+7, D+40 | None | Per-issue-date fitting |
