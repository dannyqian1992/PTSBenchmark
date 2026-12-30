# PTSB-iTransformer-DAY-v1

[English](PTSB-iTransformer-DAY-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | iTransformer |
| 模型类别 | 深度时序网络 |
| 参数量 | 76K |
| 适用任务 | D+7、D+40 |
| 协变量 | 无 |
| 训练方式 | 分段滚动训练 |
| 关键配置 | 轻量配置·实际用96点 |
| 基础实现 | TSLib及PTSBenchmark训练适配 |
| 上游实现 | thuml/Time-Series-Library@4e938a1767106324dd753b2a44832bf870a0252e |
| 适配代码快照标识 | PTSB-TSLIB-CODE-202612-v1 |
| 代码快照 | [36909ec9ec7ca0c41746db291c868211621e5a2a9e19aca652184e86c3fb935e](../manifests/tslib-code-snapshot.json) |
| 权重清单 | [63/63](../manifests/weights/PTSB-iTransformer-DAY-v1.json) |
| 权重可用性 | 受控 |
| 训练参数 | Adam；MSE；最多30轮；patience=4；学习率0.001；随机种子2026 |
| 机器可读配置 | [PTSB-iTransformer-DAY-v1.json](../configs/PTSB-iTransformer-DAY-v1.json) |

## 分段工件

| 训练数据截止 | 输入点数 | 最大输出点数 | 清单状态 |
|---|---:|---:|---|
| 20200101 | 96 | 40 | 已核验 |
| 20210101 | 96 | 40 | 已核验 |
| 20220101 | 96 | 40 | 已核验 |
| 20230101 | 96 | 40 | 已核验 |
| 20240101 | 96 | 40 | 已核验 |
| 20250101 | 96 | 40 | 已核验 |
| 20260101 | 96 | 40 | 已核验 |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| D+7 | 17 | 90.98% | 694.77 | 1057.22 | 万kWh | 90.64% | 2026-12-05 |
| D+40 | 20 | 87.86% | 969.06 | 1524.33 | 万kWh | 86.90% | 2026-12-05 |
