# 调用样例

[English](README.md)

以下示例展示评测服务的请求与响应字段结构。数值仅为演示用途构造，不代表真实样本或实际评测结果。

[request.json](request.json)保留少量历史输入行，用于说明请求结构；响应文件分别对应三类评测任务：

| 任务 | 请求示例 | 响应示例 | 预测点数 |
|---|---|---|---:|
| 日前负荷曲线预测（T+96） | [request.json](request.json) | [response.json](response.json) | 96 |
| 周前日电量预测（D+7） | — | [response-d7.json](response-d7.json) | 7 |
| 月度日电量预测（D+40） | — | [response-d40.json](response-d40.json) | 40 |

`columeNames`沿用当前线上接口字段。
