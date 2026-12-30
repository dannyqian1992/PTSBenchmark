# PTSB-Chronos-3-Large-Cov-DAY-v1

[English](PTSB-Chronos-3-Large-Cov-DAY-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | Chronos-3-Large-Cov |
| 模型类别 | 时序基础模型 |
| 参数量 | 1.5B |
| 适用任务 | D+7、D+40 |
| 协变量 | 气象实况 |
| 气象字段 | 最高气温、最低气温、平均气温 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·输入365天逐日值 |
| 官方权重 | [huggingface.co/amazon/chronos-3-large](https://huggingface.co/amazon/chronos-3-large/tree/7145d9f8c5e26d06b13dd03a26cb3276e22be9f6) |
| 权重revision | `7145d9f8c5e26d06b13dd03a26cb3276e22be9f6` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-Chronos-3-Large-Cov-DAY-v1.json](../configs/PTSB-Chronos-3-Large-Cov-DAY-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| D+7 | 1 | 96.59% | 247.20 | 434.54 | 万kWh | 96.70% | 2026-12-09 |
| D+40 | 1 | 93.71% | 451.45 | 844.83 | 万kWh | 93.59% | 2026-12-09 |
