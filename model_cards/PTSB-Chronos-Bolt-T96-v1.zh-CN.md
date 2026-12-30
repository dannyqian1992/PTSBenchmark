# PTSB-Chronos-Bolt-T96-v1

[English](PTSB-Chronos-Bolt-T96-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | Chronos-Bolt |
| 模型类别 | 时序基础模型 |
| 参数量 | 205M |
| 适用任务 | T+96 |
| 协变量 | 无 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·实际用2048点 |
| 官方权重 | [huggingface.co/amazon/chronos-bolt-base](https://huggingface.co/amazon/chronos-bolt-base/tree/5d9f166d69f47aef3401367a7b842e78fe97b121) |
| 权重revision | `5d9f166d69f47aef3401367a7b842e78fe97b121` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-Chronos-Bolt-T96-v1.json](../configs/PTSB-Chronos-Bolt-T96-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| T+96 | 9 | 97.03% | 113.25 | 197.86 | MW | 97.11% | 2026-12-10 |
