# PTSB-Chronos-2-T96-v1

[English](PTSB-Chronos-2-T96-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | Chronos-2 |
| 模型类别 | 时序基础模型 |
| 参数量 | 120M |
| 适用任务 | T+96 |
| 协变量 | 无 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·实际用8192点 |
| 官方权重 | [huggingface.co/amazon/chronos-2](https://huggingface.co/amazon/chronos-2/tree/29ec3766d36d6f73f0696f85560a422f50e8498c) |
| 权重revision | `29ec3766d36d6f73f0696f85560a422f50e8498c` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-Chronos-2-T96-v1.json](../configs/PTSB-Chronos-2-T96-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| T+96 | 6 | 97.17% | 108.25 | 187.04 | MW | 97.24% | 2026-12-11 |
