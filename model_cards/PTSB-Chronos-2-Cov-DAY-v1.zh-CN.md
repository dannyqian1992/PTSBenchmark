# PTSB-Chronos-2-Cov-DAY-v1

[English](PTSB-Chronos-2-Cov-DAY-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | Chronos-2-Cov |
| 模型类别 | 时序基础模型 |
| 参数量 | 120M |
| 适用任务 | D+7、D+40 |
| 协变量 | 气象实况 |
| 气象字段 | 最高气温、最低气温、平均气温 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·输入365天逐日值 |
| 官方权重 | [huggingface.co/amazon/chronos-2](https://huggingface.co/amazon/chronos-2/tree/29ec3766d36d6f73f0696f85560a422f50e8498c) |
| 权重revision | `29ec3766d36d6f73f0696f85560a422f50e8498c` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-Chronos-2-Cov-DAY-v1.json](../configs/PTSB-Chronos-2-Cov-DAY-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| D+7 | 3 | 95.98% | 305.12 | 507.19 | 万kWh | 96.00% | 2026-12-08 |
| D+40 | 3 | 92.77% | 529.75 | 922.43 | 万kWh | 92.60% | 2026-12-08 |
