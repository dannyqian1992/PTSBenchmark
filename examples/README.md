# Evaluation Call Examples

[中文](README.zh-CN.md)

These examples illustrate the request and response fields used by the evaluation service. All values are constructed for demonstration purposes and do not represent real samples or actual evaluation results.

[request.json](request.json) retains a small number of historical input rows to illustrate the request structure. The response files provide prediction outputs for the three evaluation tasks:

| Task | Request example | Response example | Prediction points |
|---|---|---|---:|
| Day-ahead load curve forecasting (T+96) | [request.json](request.json) | [response.json](response.json) | 96 |
| Week-ahead daily electricity forecasting (D+7) | — | [response-d7.json](response-d7.json) | 7 |
| Month-ahead daily electricity forecasting (D+40) | — | [response-d40.json](response-d40.json) | 40 |

`columeNames` is retained from the current online interface.
