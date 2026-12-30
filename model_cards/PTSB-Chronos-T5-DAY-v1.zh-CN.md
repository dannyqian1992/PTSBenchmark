# PTSB-Chronos-T5-DAY-v1

[English](PTSB-Chronos-T5-DAY-v1.md)

| 字段 | 值 |
|---|---|
| 模型架构 | Chronos-T5 |
| 模型类别 | 时序基础模型 |
| 参数量 | 200M |
| 适用任务 | D+7、D+40 |
| 协变量 | 无 |
| 训练方式 | 零样本推理 |
| 关键配置 | 公开预训练权重·输入365天逐日值 |
| 官方权重 | [huggingface.co/amazon/chronos-t5-base](https://huggingface.co/amazon/chronos-t5-base/tree/ad294eaacead15db499b740ea4122266dd2a81a2) |
| 权重revision | `ad294eaacead15db499b740ea4122266dd2a81a2` |
| 权重可用性 | 公开 |
| 机器可读配置 | [PTSB-Chronos-T5-DAY-v1.json](../configs/PTSB-Chronos-T5-DAY-v1.json) |

## 榜单结果

| 任务 | 排名 | 准确率 | MAE | RMSE | 单位 | 加权准确率 | 评测日期 |
|---|---:|---:|---:|---:|---|---:|---|
| D+7 | 7 | 95.01% | 394.86 | 665.04 | 万kWh | 94.95% | 2026-12-04 |
| D+40 | 7 | 90.49% | 747.17 | 1234.63 | 万kWh | 90.06% | 2026-12-04 |
