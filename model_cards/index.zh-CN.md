# 模型版本索引

[English](index.md)

模型卡是具体模型评测版本的结构化档案，记录实现、配置、工件和对应榜单成绩。榜单条目通过评测版本标识与模型卡关联；同一模型卡可包含多个任务的成绩。

| 评测版本 | 模型类别 | 任务 | 协变量 | 训练方式 |
|---|---|---|---|---|
| [PTSB-Chronos-2-Cov-T96-v1](PTSB-Chronos-2-Cov-T96-v1.zh-CN.md) | 时序基础模型 | T+96 | 气象实况 | 零样本推理 |
| [PTSB-Chronos-2-T96-v1](PTSB-Chronos-2-T96-v1.zh-CN.md) | 时序基础模型 | T+96 | 无 | 零样本推理 |
| [PTSB-Chronos-3-Large-Cov-T96-v1](PTSB-Chronos-3-Large-Cov-T96-v1.zh-CN.md) | 时序基础模型 | T+96 | 气象实况 | 零样本推理 |
| [PTSB-Chronos-3-Large-T96-v1](PTSB-Chronos-3-Large-T96-v1.zh-CN.md) | 时序基础模型 | T+96 | 无 | 零样本推理 |
| [PTSB-Chronos-Bolt-T96-v1](PTSB-Chronos-Bolt-T96-v1.zh-CN.md) | 时序基础模型 | T+96 | 无 | 零样本推理 |
| [PTSB-Chronos-T5-T96-v1](PTSB-Chronos-T5-T96-v1.zh-CN.md) | 时序基础模型 | T+96 | 无 | 零样本推理 |
| [PTSB-TimesFM-3.0-Cov-T96-v1](PTSB-TimesFM-3.0-Cov-T96-v1.zh-CN.md) | 时序基础模型 | T+96 | 气象实况 | 零样本推理 |
| [PTSB-TimesFM-3.0-T96-v1](PTSB-TimesFM-3.0-T96-v1.zh-CN.md) | 时序基础模型 | T+96 | 无 | 零样本推理 |
| [PTSB-GBDT-Cov-T96-v1](PTSB-GBDT-Cov-T96-v1.zh-CN.md) | 机器学习 | T+96 | 气象实况 | 逐期现场拟合 |
| [PTSB-GBDT-T96-v1](PTSB-GBDT-T96-v1.zh-CN.md) | 机器学习 | T+96 | 无 | 逐期现场拟合 |
| [PTSB-LightGBM-Cov-T96-v1](PTSB-LightGBM-Cov-T96-v1.zh-CN.md) | 机器学习 | T+96 | 气象实况 | 逐期现场拟合 |
| [PTSB-LightGBM-T96-v1](PTSB-LightGBM-T96-v1.zh-CN.md) | 机器学习 | T+96 | 无 | 逐期现场拟合 |
| [PTSB-XGBoost-Cov-T96-v1](PTSB-XGBoost-Cov-T96-v1.zh-CN.md) | 机器学习 | T+96 | 气象实况 | 逐期现场拟合 |
| [PTSB-XGBoost-T96-v1](PTSB-XGBoost-T96-v1.zh-CN.md) | 机器学习 | T+96 | 无 | 逐期现场拟合 |
| [PTSB-Autoformer-T96-v1](PTSB-Autoformer-T96-v1.zh-CN.md) | 深度时序网络 | T+96 | 无 | 分段滚动训练 |
| [PTSB-DLinear-T96-v1](PTSB-DLinear-T96-v1.zh-CN.md) | 深度时序网络 | T+96 | 无 | 分段滚动训练 |
| [PTSB-LSTM-T96-v1](PTSB-LSTM-T96-v1.zh-CN.md) | 深度时序网络 | T+96 | 无 | 分段滚动训练 |
| [PTSB-PatchTST-T96-v1](PTSB-PatchTST-T96-v1.zh-CN.md) | 深度时序网络 | T+96 | 无 | 分段滚动训练 |
| [PTSB-TSMixer-T96-v1](PTSB-TSMixer-T96-v1.zh-CN.md) | 深度时序网络 | T+96 | 无 | 分段滚动训练 |
| [PTSB-TiDE-T96-v1](PTSB-TiDE-T96-v1.zh-CN.md) | 深度时序网络 | T+96 | 无 | 分段滚动训练 |
| [PTSB-TimesNet-T96-v1](PTSB-TimesNet-T96-v1.zh-CN.md) | 深度时序网络 | T+96 | 无 | 分段滚动训练 |
| [PTSB-iTransformer-T96-v1](PTSB-iTransformer-T96-v1.zh-CN.md) | 深度时序网络 | T+96 | 无 | 分段滚动训练 |
| [PTSB-Prophet-Cov-T96-v1](PTSB-Prophet-Cov-T96-v1.zh-CN.md) | 统计模型 | T+96 | 气象实况+节假日 | 逐期现场拟合 |
| [PTSB-Prophet-T96-v1](PTSB-Prophet-T96-v1.zh-CN.md) | 统计模型 | T+96 | 无 | 逐期现场拟合 |
| [PTSB-Chronos-2-Cov-DAY-v1](PTSB-Chronos-2-Cov-DAY-v1.zh-CN.md) | 时序基础模型 | D+7、D+40 | 气象实况 | 零样本推理 |
| [PTSB-Chronos-2-DAY-v1](PTSB-Chronos-2-DAY-v1.zh-CN.md) | 时序基础模型 | D+7、D+40 | 无 | 零样本推理 |
| [PTSB-Chronos-3-Large-Cov-DAY-v1](PTSB-Chronos-3-Large-Cov-DAY-v1.zh-CN.md) | 时序基础模型 | D+7、D+40 | 气象实况 | 零样本推理 |
| [PTSB-Chronos-3-Large-DAY-v1](PTSB-Chronos-3-Large-DAY-v1.zh-CN.md) | 时序基础模型 | D+7、D+40 | 无 | 零样本推理 |
| [PTSB-Chronos-Bolt-DAY-v1](PTSB-Chronos-Bolt-DAY-v1.zh-CN.md) | 时序基础模型 | D+7、D+40 | 无 | 零样本推理 |
| [PTSB-Chronos-T5-DAY-v1](PTSB-Chronos-T5-DAY-v1.zh-CN.md) | 时序基础模型 | D+7、D+40 | 无 | 零样本推理 |
| [PTSB-TimesFM-3.0-Cov-DAY-v1](PTSB-TimesFM-3.0-Cov-DAY-v1.zh-CN.md) | 时序基础模型 | D+7、D+40 | 气象实况 | 零样本推理 |
| [PTSB-TimesFM-3.0-DAY-v1](PTSB-TimesFM-3.0-DAY-v1.zh-CN.md) | 时序基础模型 | D+7、D+40 | 无 | 零样本推理 |
| [PTSB-GBDT-Cov-DAY-v1](PTSB-GBDT-Cov-DAY-v1.zh-CN.md) | 机器学习 | D+7、D+40 | 气象实况 | 逐期现场拟合 |
| [PTSB-GBDT-DAY-v1](PTSB-GBDT-DAY-v1.zh-CN.md) | 机器学习 | D+7、D+40 | 无 | 逐期现场拟合 |
| [PTSB-LightGBM-Cov-DAY-v1](PTSB-LightGBM-Cov-DAY-v1.zh-CN.md) | 机器学习 | D+7、D+40 | 气象实况 | 逐期现场拟合 |
| [PTSB-LightGBM-DAY-v1](PTSB-LightGBM-DAY-v1.zh-CN.md) | 机器学习 | D+7、D+40 | 无 | 逐期现场拟合 |
| [PTSB-XGBoost-Cov-DAY-v1](PTSB-XGBoost-Cov-DAY-v1.zh-CN.md) | 机器学习 | D+7、D+40 | 气象实况 | 逐期现场拟合 |
| [PTSB-XGBoost-DAY-v1](PTSB-XGBoost-DAY-v1.zh-CN.md) | 机器学习 | D+7、D+40 | 无 | 逐期现场拟合 |
| [PTSB-Autoformer-DAY-v1](PTSB-Autoformer-DAY-v1.zh-CN.md) | 深度时序网络 | D+7、D+40 | 无 | 分段滚动训练 |
| [PTSB-DLinear-DAY-v1](PTSB-DLinear-DAY-v1.zh-CN.md) | 深度时序网络 | D+7、D+40 | 无 | 分段滚动训练 |
| [PTSB-LSTM-DAY-v1](PTSB-LSTM-DAY-v1.zh-CN.md) | 深度时序网络 | D+7、D+40 | 无 | 分段滚动训练 |
| [PTSB-PatchTST-DAY-v1](PTSB-PatchTST-DAY-v1.zh-CN.md) | 深度时序网络 | D+7、D+40 | 无 | 分段滚动训练 |
| [PTSB-TSMixer-DAY-v1](PTSB-TSMixer-DAY-v1.zh-CN.md) | 深度时序网络 | D+7、D+40 | 无 | 分段滚动训练 |
| [PTSB-TiDE-DAY-v1](PTSB-TiDE-DAY-v1.zh-CN.md) | 深度时序网络 | D+7、D+40 | 无 | 分段滚动训练 |
| [PTSB-TimesNet-DAY-v1](PTSB-TimesNet-DAY-v1.zh-CN.md) | 深度时序网络 | D+7、D+40 | 无 | 分段滚动训练 |
| [PTSB-iTransformer-DAY-v1](PTSB-iTransformer-DAY-v1.zh-CN.md) | 深度时序网络 | D+7、D+40 | 无 | 分段滚动训练 |
| [PTSB-ARIMA-DAY-v1](PTSB-ARIMA-DAY-v1.zh-CN.md) | 统计模型 | D+7、D+40、T+96 | 无 | 逐期现场拟合 |
| [PTSB-Prophet-Cov-DAY-v1](PTSB-Prophet-Cov-DAY-v1.zh-CN.md) | 统计模型 | D+7、D+40 | 气象实况+节假日 | 逐期现场拟合 |
| [PTSB-Prophet-DAY-v1](PTSB-Prophet-DAY-v1.zh-CN.md) | 统计模型 | D+7、D+40 | 无 | 逐期现场拟合 |
