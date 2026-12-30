# PTSB-Chronos-Bolt-DAY-v1

[English](PTSB-Chronos-Bolt-DAY-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | Chronos-Bolt |
| 模型类别 | 时序基础模型 |
| 参数量 | 205M |
| 适用任务 | D+7、D+40 |
| 协变量 | 无 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·输入365天逐日值 |
| 官方权重 | [huggingface.co/amazon/chronos-bolt-base](https://huggingface.co/amazon/chronos-bolt-base/tree/5d9f166d69f47aef3401367a7b842e78fe97b121) |
| 权重revision | `5d9f166d69f47aef3401367a7b842e78fe97b121` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-Chronos-Bolt-DAY-v1.json](../configs/PTSB-Chronos-Bolt-DAY-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| D+7 | 8 | 94.92% | 401.75 | 669.02 | 万kWh | 94.83% | 2026-12-04 |
| D+40 | 9 | 90.34% | 752.54 | 1243.87 | 万kWh | 89.96% | 2026-12-04 |
