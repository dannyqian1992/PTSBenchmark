# PTSB-Chronos-T5-T96-v1

[English](PTSB-Chronos-T5-T96-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | Chronos-T5 |
| 模型类别 | 时序基础模型 |
| 参数量 | 200M |
| 适用任务 | T+96 |
| 协变量 | 无 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·实际用512点 |
| 官方权重 | [huggingface.co/amazon/chronos-t5-base](https://huggingface.co/amazon/chronos-t5-base/tree/ad294eaacead15db499b740ea4122266dd2a81a2) |
| 权重revision | `ad294eaacead15db499b740ea4122266dd2a81a2` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-Chronos-T5-T96-v1.json](../configs/PTSB-Chronos-T5-T96-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| T+96 | 16 | 96.80% | 124.82 | 214.68 | MW | 96.86% | 2026-12-11 |
