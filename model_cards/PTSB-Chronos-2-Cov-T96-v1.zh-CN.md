# PTSB-Chronos-2-Cov-T96-v1

[English](PTSB-Chronos-2-Cov-T96-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | Chronos-2-Cov |
| 模型类别 | 时序基础模型 |
| 参数量 | 120M |
| 适用任务 | T+96 |
| 协变量 | 气象实况 |
| 气象字段 | 平均气温、最高气温、最低气温、湿度、降雨量、风速 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·实际用8192点 |
| 官方权重 | [huggingface.co/amazon/chronos-2](https://huggingface.co/amazon/chronos-2/tree/29ec3766d36d6f73f0696f85560a422f50e8498c) |
| 权重revision | `29ec3766d36d6f73f0696f85560a422f50e8498c` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-Chronos-2-Cov-T96-v1.json](../configs/PTSB-Chronos-2-Cov-T96-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| T+96 | 3 | 97.42% | 95.43 | 163.55 | MW | 97.53% | 2026-12-10 |
