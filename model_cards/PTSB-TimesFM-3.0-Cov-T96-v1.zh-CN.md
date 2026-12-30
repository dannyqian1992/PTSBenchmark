# PTSB-TimesFM-3.0-Cov-T96-v1

[English](PTSB-TimesFM-3.0-Cov-T96-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | TimesFM-3.0-Cov |
| 模型类别 | 时序基础模型 |
| 参数量 | 330M |
| 适用任务 | T+96 |
| 协变量 | 气象实况 |
| 气象字段 | 平均气温、最高气温、最低气温、湿度、降雨量、风速 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·实际用2048点 |
| 官方权重 | [huggingface.co/google/timesfm-3.0-pytorch](https://huggingface.co/google/timesfm-3.0-pytorch/tree/297aa8f81ab7e152fa70c00de64e2da596d50572) |
| 权重revision | `297aa8f81ab7e152fa70c00de64e2da596d50572` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-TimesFM-3.0-Cov-T96-v1.json](../configs/PTSB-TimesFM-3.0-Cov-T96-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| T+96 | 4 | 97.41% | 96.70 | 167.14 | MW | 97.50% | 2026-12-12 |
