# PTSB-Chronos-3-Large-DAY-v1

[English](PTSB-Chronos-3-Large-DAY-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | Chronos-3-Large |
| 模型类别 | 时序基础模型 |
| 参数量 | 1.5B |
| 适用任务 | D+7、D+40 |
| 协变量 | 无 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·输入365天逐日值 |
| 官方权重 | [huggingface.co/amazon/chronos-3-large](https://huggingface.co/amazon/chronos-3-large/tree/7145d9f8c5e26d06b13dd03a26cb3276e22be9f6) |
| 权重revision | `7145d9f8c5e26d06b13dd03a26cb3276e22be9f6` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-Chronos-3-Large-DAY-v1.json](../configs/PTSB-Chronos-3-Large-DAY-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| D+7 | 4 | 95.48% | 354.35 | 604.20 | 万kWh | 95.50% | 2026-12-09 |
| D+40 | 4 | 91.95% | 610.87 | 1037.32 | 万kWh | 91.78% | 2026-12-09 |
