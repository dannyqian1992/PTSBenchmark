# PTSB-TimesFM-3.0-Cov-DAY-v1

[English](PTSB-TimesFM-3.0-Cov-DAY-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | TimesFM-3.0-Cov |
| 模型类别 | 时序基础模型 |
| 参数量 | 330M |
| 适用任务 | D+7、D+40 |
| 协变量 | 气象实况 |
| 气象字段 | 最高气温、最低气温、平均气温 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·输入365天逐日值 |
| 官方权重 | [huggingface.co/google/timesfm-3.0-pytorch](https://huggingface.co/google/timesfm-3.0-pytorch/tree/297aa8f81ab7e152fa70c00de64e2da596d50572) |
| 权重revision | `297aa8f81ab7e152fa70c00de64e2da596d50572` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-TimesFM-3.0-Cov-DAY-v1.json](../configs/PTSB-TimesFM-3.0-Cov-DAY-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| D+7 | 2 | 96.25% | 277.21 | 477.60 | 万kWh | 96.30% | 2026-12-08 |
| D+40 | 2 | 93.08% | 502.11 | 891.72 | 万kWh | 92.91% | 2026-12-08 |
