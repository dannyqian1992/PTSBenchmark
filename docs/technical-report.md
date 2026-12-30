# PTSBenchmark (v1.0.0) Technical Report

<strong>Power Time Series Benchmark · v1.0.0</strong>

[中文](technical-report.zh-CN.md)

## Contents

- [Abstract](#abstract)
- [1. Introduction](#1-introduction)
- [2. Benchmark Composition](#2-benchmark-composition)
- [3. Evaluation Tasks](#3-evaluation-tasks)
- [4. Evaluation Data](#4-evaluation-data)
- [5. Evaluation Protocol](#5-evaluation-protocol)
- [6. Model Training and Inference](#6-model-training-and-inference)
- [7. Evaluation Workflow](#7-evaluation-workflow)
- [8. Metrics and Ranking Rules](#8-metrics-and-ranking-rules)
- [9. Model Versions and Experimental Configurations](#9-model-versions-and-experimental-configurations)
- [10. Evaluation Results](#10-evaluation-results)
- [11. Limitations](#11-limitations)
- Appendices
  - [Appendix A: Model Version Summary](#appendix-a-model-version-summary)
  - [Appendix B: Internal Weight Manifest Summary](#appendix-b-internal-weight-manifest-summary)
  - [Appendix C: Evaluation Call Example](#appendix-c-evaluation-call-example)
  - [Appendix D: Versioning and Integrity](#appendix-d-versioning-and-integrity)

## Abstract

PTSBenchmark is an evaluation benchmark for power time series data. This release focuses on the predictive capability of time series forecasting models and includes three tasks: day-ahead load curve forecasting (T+96), week-ahead daily electricity forecasting (D+7), and month-ahead daily electricity forecasting (D+40). It covers statistical models, machine learning models, deep time series networks, and time series foundation models.

The benchmark uses "region × forecast issue date" (hereafter, "issue date") as its sample unit and conducts forecasting and scoring through daily rolling evaluation. Accuracy is the primary metric, supplemented by MAE, RMSE, and load-/electricity-weighted accuracy. This release contains 49 evaluated model versions, 75 leaderboard entries, 5 sets of identifiers for publicly available pretrained weights, and 16 manifests for internally trained weights.

## 1. Introduction

Power load and electricity consumption forecasting are fundamental to grid operation, electricity trading, and demand-side management. Models differ in input length, training method, covariate usage, and inference cost, making it necessary to compare their capabilities under well-defined tasks and data processing rules.

Built on real-world power utility data and operational scenarios, PTSBenchmark compares the end-to-end performance of different models through unified task construction, input constraints, and scoring rules, providing a reference for capability assessment and model selection across technical approaches. This release focuses on forecasting tasks and evaluates historical trend and periodicity modeling, extrapolation across different forecast horizons, and the effect of weather covariates on predictions.

Leaderboard results reflect the performance of specific model versions and their training and inference configurations on this benchmark. They do not represent every implementation of a model architecture, nor do they constitute controlled comparisons using identical training data and model sizes.

## 2. Benchmark Composition

The evaluation benchmark consists of <strong>evaluation tasks, evaluation data, and an evaluation protocol</strong>, which together define the tasks on which models are evaluated, the samples they use, and the rules by which they are assessed.

- <strong>Evaluation tasks</strong> are derived from real operational scenarios and specify the forecast target, issuance schedule, forecast horizon, and sample unit. This release includes T+96, D+7, and D+40.

- <strong>Evaluation data</strong> provide model inputs and ground truth for scoring. For each task, the evaluation set is constructed from a defined data scope and slicing rules, with samples organized by "region × issue date".

- <strong>The evaluation protocol</strong> standardizes model inputs, forecast horizons, output formats, training and evaluation windows, covariates and temporal conventions for weather data, metric aggregation, ranking, and failure handling.

PTSBenchmark also provides a runtime platform for benchmark configuration, model integration, task scheduling, call logging, metric computation, and leaderboard services. Benchmark versions and platform versions are managed separately. In this report, "platform" refers specifically to this execution environment.

A model's context length and network parameters belong to its model version configuration, while task partitioning, concurrency, and resource allocation belong to the runtime configuration. Model versions identify the objects under evaluation, and evaluation runs record their execution. Benchmark versions, model versions, and run records together support result traceability.

## 3. Evaluation Tasks

Derived from real operational scenarios, this release defines three evaluation tasks: <strong>day-ahead load curve forecasting (T+96), week-ahead daily electricity forecasting (D+7), and month-ahead daily electricity forecasting (D+40)</strong>, corresponding to day-ahead dispatch, week-ahead planning, and month-ahead planning, respectively.

All three tasks roll forward daily throughout the evaluation period. For issue date D, T+96 forecasts the 96 load points from 00:00 to 23:45 on D+1, D+7 forecasts daily electricity from D+1 through D+7, and D+40 forecasts daily electricity from D+1 through D+40. Historical input through the issue date includes the issue date itself.

The following table lists the historical input and forecast target for each task. Issue dates are determined by each task's data slicing rules and actual evaluation window; see Section 4 for data construction. Each issue date covers 9 regions, and the number of samples per model is calculated as "issue dates × 9". Each sample contains 96, 7, or 40 forecast points, respectively, and the number of evaluation points is calculated as "samples × forecast points per sample".

| Task | Historical input provided by platform | Forecast target | Issue dates | Samples per model | Evaluation points per model |
|---|---|---|---:|---:|---:|
| T+96 | 365 days × 96 points through the issue date, totaling 35,040 points | 96-point load curve for the following day | 775 | 6,975 | 669,600 |
| D+7 | Daily values covering 365 days through the issue date | Daily electricity for the next 7 days | 2,359 | 21,231 | 148,617 |
| D+40 | Daily values covering 365 days through the issue date | Daily electricity for the next 40 days | 2,326 | 20,934 | 837,360 |

The calculations are as follows:

- T+96: 775 × 9 = 6,975 samples, and 6,975 × 96 = 669,600 evaluation points;
- D+7: 2,359 × 9 = 21,231 samples, and 21,231 × 7 = 148,617 evaluation points;
- D+40: 2,326 × 9 = 20,934 samples, and 20,934 × 40 = 837,360 evaluation points.

The historical input length provided by the platform and each model's actual context length are recorded separately. Models may truncate the input according to their own architectures; actual input lengths are documented in the model cards. Cross-year evaluation covers scenarios including the Spring Festival, summer peak, winter peak, and off-peak periods.

## 4. Evaluation Data

### 4.1 Operational Data in This Release

This release uses two types of operational data: <strong>customer-side electricity consumption and dispatch load</strong>, both covering 9 regions. Customer-side daily electricity consumption is recorded at daily resolution from 2019-01-01 through 2026-06-22. Dispatch load is recorded as 96-point load curves from 2019-01-01 through 2026-10-11.

The load curve task uses dispatch load sequences at 15-minute resolution, while the daily electricity tasks use daily customer-side electricity consumption sequences. Models forecast each regional sequence separately; the main leaderboard does not implicitly mix different business dimensions or parallel sequences.

### 4.2 Evaluation Set Construction

The evaluation set is constructed from the operational data according to task definitions and slicing rules, selecting regions, historical intervals, issue dates, target intervals, and associated weather data. Daily electricity tasks organize historical inputs and targets as daily sequences, while T+96 organizes them as 96-point curves.

For each issue date, a slice contains both the model input and the ground truth required for scoring: <strong>historical input extends through the issue date, and the forecast target begins on D+1</strong>. D+7 retains the next 7 daily points, D+40 retains the next 40 daily points, and T+96 retains the 96 curve points for the following day. Daily rolling issue dates produce samples across seasons and years.

### 4.3 Actual Evaluation Windows

The evaluation windows are 2024-02-05 through 2026-03-20 for T+96, 2020-02-03 through 2026-06-16 for D+7, and 2020-01-20 through 2026-05-13 for D+40. Each task uses only the data slices required for its corresponding window; the source data range is not equivalent to the actual evaluation scope.

### 4.4 Weather Covariates

Source weather data include actual observations of temperature, humidity, rainfall, wind speed, and other variables. <strong>Models differ in the covariate fields and processing methods they use; see the model cards for specific configurations.</strong>

Covariate-enabled evaluation uses weather observations during the forecast horizon, representing idealized weather information. Its results are not equivalent to the accuracy achievable in production using real weather forecasts. Except for weather observations during the forecast horizon, all input data are strictly limited to information available through the issue date; configurations without covariates do not provide models with weather data for the forecast horizon.

### 4.5 Data Versioning and Public Scope

Evaluation data are constructed from operational data according to slicing rules. Each benchmark version corresponds to fixed evaluation data and an evaluation protocol, and models are evaluated under the same version to produce comparable results.

<strong>The operational database may continue to evolve, while the evaluation data and protocol of a published benchmark version remain unchanged.</strong> Substantive changes to the data or protocol are released as a new version; newly added models enter the leaderboard through new evaluation rounds.

Raw operational data, point-level details, and internal snapshot files are <strong>not publicly available at this stage</strong> and are retained only in a controlled environment. Public materials describe data coverage, task construction, and aggregated results; they do not provide downloads of raw operational data.

## 5. Evaluation Protocol

The evaluation protocol <strong>standardizes how models generate predictions and how results are assessed</strong>, enabling comparable scores across models under the same task and data conditions.

### 5.1 Region-Specific Evaluation and Input/Output

<strong>The platform organizes evaluation separately by region.</strong> Historical inputs and forecast targets are constructed independently for each region, and models return predictions for each region separately. The primary metric is first calculated for each "region × issue date" sample and then averaged equally across all samples. Scoring based on load or electricity aggregated across regions is not used as a substitute for region-specific scoring. Load-/electricity-weighted accuracy, which accounts for regional scale, is calculated separately as an auxiliary metric.

For each task, the platform provides historical load or electricity sequences through the issue date, including the issue date itself. Models truncate the input according to their own context windows and return the complete forecast sequence required by the protocol: 96 curve points for the following day for T+96, 7 daily points for D+7, and 40 daily points for D+40. A response with an incorrect number of points or a call timeout is marked as failed.

### 5.2 Covariates and Temporal Conventions for Weather Data

Configurations with and without covariates are recorded as separate model versions. Tree models and time series foundation models for the daily electricity tasks use maximum, minimum, and average temperature. T+96 covariate models additionally use humidity, rainfall, and wind speed, while Prophet-Cov also includes holiday features. See Section 4.4 and the model cards for specific fields.

Covariate-enabled evaluation uses weather observations during the forecast horizon, representing <strong>idealized weather information</strong>; configurations without covariates do not provide models with weather data for the forecast horizon. Except for weather observations during the forecast horizon, all input data are limited to information available through the issue date.

### 5.3 Training and Evaluation Windows

<strong>Annual training segments are divided by issue year.</strong> For deep time series networks trained in segments, an issue date in year Y uses weights whose training cutoff is January 1 of that year; only historical data before that cutoff are used for training.

- <strong>Daily electricity tasks</strong>: Issue dates in 2020 use weights with a training cutoff of 2020-01-01, issue dates in 2021 use weights with a cutoff of 2021-01-01, and so on through 2026. Each weight set is trained only on data before its corresponding cutoff, producing 7 training segments for the 7 issue years.
- <strong>T+96 task</strong>: Issue dates in 2024 use weights with a training cutoff of 2024-01-01, issue dates in 2025 use weights with a cutoff of 2025-01-01, and issue dates in 2026 use weights with a cutoff of 2026-01-01, producing 3 training segments.

Actual training windows, context lengths, and network parameters are recorded in the model versions. Statistical and machine learning models are fitted separately for each issue date and do not use the segmented weights described above. Task partitioning, concurrency, and resource allocation belong to the runtime configuration.

### 5.4 Metrics and Response Rules

Accuracy is the primary metric, supplemented by MAE, RMSE, and load-/electricity-weighted accuracy. Points with zero or missing ground truth are excluded from aggregation. The accuracy of a failed sample is counted as zero in the average, and rankings use unrounded scores. See Section 8 for the complete formulas.

## 6. Model Training and Inference

### 6.1 Statistical Models

<strong>Statistical models re-estimate their parameters for each issue date.</strong> Each model is fitted to the historical sequence available at that time and then generates predictions for the forecast horizon. No single fitted parameter set is shared across issue dates.

In this release, ARIMA uses a fixed order for per-issue-date fitting. Prophet additionally configures seasonality, holidays, and optional weather exogenous variables. See Section 9.4 and the model cards for specific parameters.

### 6.2 Machine Learning Models

<strong>Machine learning models perform feature construction and training for each issue date.</strong> The historical window is first converted into training samples. A tree model then fits the relationship between input features and target values before generating predictions for the forecast horizon.

XGBoost, LightGBM, and GBDT in this release share the per-issue-date training mechanism. Tree counts, depths, and configurations with or without weather covariates are recorded separately. See Section 9.4 and the model cards for implementation details.

### 6.3 Deep Time Series Networks

<strong>Deep time series networks use segment-based training, issue-date weight routing, and frozen inference.</strong> Models are first trained offline by training segment and region. During inference, the weights corresponding to the issue date are selected, the input is truncated to the model context, and predictions for the entire forecast horizon are generated in a single pass without further weight updates.

The eight deep architectures in this release share this mechanism. Training segments, input lengths, parameter counts, and weight manifests are recorded separately. See Section 9.1 and the model cards for specific models.

### 6.4 Time Series Foundation Models

<strong>Time series foundation models perform zero-shot inference with fixed pretrained weights.</strong> After loading public weights, each model generates predictions from the input context and covariate configuration without further training on the benchmark data.

This release uses the Chronos and TimesFM model families. Official weight repositories, revisions, and context configurations are listed in Section 9.2 and the model cards.

### 6.5 Comparison Boundaries

All models use unified task construction, input constraints, and scoring rules, but <strong>their training data sources, model sizes, and computational costs differ</strong>. The pretraining corpora of public pretrained models are not controlled by this benchmark; the benchmark only constrains additional training on its operational data.

## 7. Evaluation Workflow

Starting from operational scenarios, the runtime platform converts task requirements into benchmark versions and model scores through the following steps:

1. <strong>Define the operational scenario and task</strong>  
   Specify the forecast target, issuance schedule, forecast horizon, and sample unit for day-ahead dispatch, week-ahead planning, or month-ahead planning.

2. <strong>Construct evaluation data and define the protocol</strong>  
   Select operational sequences, historical intervals, and forecast targets according to the slicing rules to form the evaluation set. Configure inputs and outputs, covariates, training segments, evaluation windows, and scoring rules at the same time.

3. <strong>Establish the benchmark version</strong>  
   Fix the evaluation data and protocol, record the data snapshot and fingerprint, and create a benchmark version that can be reused across models.

4. <strong>Issue rolling tasks and execute models</strong>  
   Roll forward daily using "region × issue date" samples and package inputs according to the protocol. Statistical and machine learning models are fitted for each issue date, deep time series networks select weights for the corresponding training segment, and time series foundation models perform inference with fixed pretrained weights. A response with an incorrect number of points or a call timeout is marked as failed.

5. <strong>Score individual points and aggregate results</strong>  
   Calculate point-level accuracy, absolute error, and squared error against the ground truth. Aggregate point-level values into sample metrics and then average equally across samples. Calculate load-/electricity-weighted accuracy separately as an auxiliary metric.

6. <strong>Archive model versions and evaluation results</strong>  
   Associate scores with the benchmark version, model version, key configuration, artifact manifest, and evaluation date, and create a fixed leaderboard for each evaluation round.

The workflow is summarized below:

```mermaid
flowchart TB
    A[Operational scenarios and task definitions] --> B[Construct evaluation data]
    A --> C[Define evaluation protocol]
    B --> D[Establish benchmark version]
    C --> D
    D --> E[Rolling evaluation tasks]
    F[Model versions and model cards] --> G[Model training or inference]
    C --> G
    E --> G
    G --> H[Point-level scoring and sample aggregation]
    H --> I[Fixed leaderboards and evaluation rounds]
    I --> J[Result verification and version archiving]
```

## 8. Metrics and Ranking Rules

Let $i$ denote a sample, $t$ a valid evaluation point within the sample, $n_i$ the number of valid points, $N$ the total number of samples, $y_{it}$ the ground truth, and $\hat y_{it}$ the predicted value.

### 8.1 Accuracy

Point-level accuracy:

$$
a_{it}=\max\left(0,1-\frac{|\hat y_{it}-y_{it}|}{|y_{it}|}\right)
$$

Sample accuracy and leaderboard accuracy:

$$
A_i=\frac{1}{n_i}\sum_{t=1}^{n_i}a_{it},\qquad A=\frac{1}{N}\sum_{i=1}^{N}A_i
$$

The leaderboard displays accuracy as a percentage; <strong>higher values are better</strong>.

### 8.2 MAE

$$
MAE_i=\frac{1}{n_i}\sum_{t=1}^{n_i}|\hat y_{it}-y_{it}|,\qquad MAE=\frac{1}{N}\sum_{i=1}^{N}MAE_i
$$

MAE measures the average magnitude of absolute errors; <strong>lower values are better</strong>.

### 8.3 RMSE

$$
RMSE_i=\sqrt{\frac{1}{n_i}\sum_{t=1}^{n_i}(\hat y_{it}-y_{it})^2},\qquad RMSE=\frac{1}{N}\sum_{i=1}^{N}RMSE_i
$$

RMSE assigns greater weight to larger errors; <strong>lower values are better</strong>. MAE and RMSE are measured in MW for T+96 and in 10,000 kWh for the daily electricity tasks.

### 8.4 Load-/Electricity-Weighted Accuracy

Let $w_r$ be the average actual load or electricity consumption of region $r$ during the evaluation period, and let $A_r$ be the accuracy for that region. Using $w_r$ as the weight, the regional accuracies are combined to obtain load-/electricity-weighted accuracy:

$$
A_w=\frac{\sum_r w_rA_r}{\sum_r w_r}
$$

The main leaderboard accuracy uses equally weighted regional samples, while weighted accuracy serves as an auxiliary metric that reflects differences in regional scale.

### 8.5 Invalid Points, Failed Samples, and Ranking

Points with zero or missing ground truth are excluded from accuracy, MAE, and RMSE aggregation. Models must return all forecast points required by the task. A response with an incorrect number of points or a call timeout is marked as failed, and that sample's accuracy is counted as zero in the average. MAE and RMSE are calculated only from successfully returned, valid prediction–ground-truth pairs; no zero error is fabricated for failed samples. Accordingly, $N$ in the accuracy formula includes failed samples, whereas $N$ in the MAE and RMSE formulas includes only samples with valid error points. Rankings use the original, unrounded scores.

## 9. Model Versions and Experimental Configurations

This release contains <strong>49 evaluated model versions</strong>. Public pretrained models are identified by their official repositories and revisions. Internally trained models are identified by code snapshots, training configurations, and weight manifests. Models fitted separately for each issue date are identified by implementation libraries, parameters, and fitting protocols.

A model card is the structured record of a specific model evaluation version. Each leaderboard entry links to a model card through its evaluation version identifier. The model card records the implementation version, parameter count, covariates, training configuration, weights or fitting protocol, and corresponding leaderboard results.

### 9.1 Participating Models and Settings

| Model category | Participating models | Setting |
|---|---|---|
| Statistical models | ARIMA, Prophet (with/without covariates) | Fitted for each issue date |
| Machine learning models | XGBoost (with/without covariates), LightGBM (with/without covariates), GBDT (with/without covariates) | Trained for each issue date |
| Deep time series networks | LSTM, DLinear, TSMixer, TiDE, PatchTST, iTransformer, Autoformer, TimesNet | Segment-based training with issue-date weight routing |
| Time series foundation models | Chronos-3-Large (with/without covariates), Chronos-2 (with/without covariates), Chronos-Bolt, Chronos-T5, TimesFM-3.0 (with/without covariates) | Fixed pretrained weights, with context configured according to model capabilities |

### 9.2 Public Pretrained Weights

| Model | Official repository | Revision |
|---|---|---|
| Chronos-2 | https://huggingface.co/amazon/chronos-2 | `29ec3766d36d6f73f0696f85560a422f50e8498c` |
| Chronos-Bolt-Base | https://huggingface.co/amazon/chronos-bolt-base | `5d9f166d69f47aef3401367a7b842e78fe97b121` |
| Chronos-T5-Base | https://huggingface.co/amazon/chronos-t5-base | `ad294eaacead15db499b740ea4122266dd2a81a2` |
| Chronos-3-Large | https://huggingface.co/amazon/chronos-3-large | `7145d9f8c5e26d06b13dd03a26cb3276e22be9f6` |
| TimesFM-3.0-PyTorch | https://huggingface.co/google/timesfm-3.0-pytorch | `297aa8f81ab7e152fa70c00de64e2da596d50572` |

### 9.3 Internal Training Configurations

The eight deep time series networks in this release fall into two categories by implementation source:

- **Seven models based on TSLib**: DLinear, TSMixer, TiDE, PatchTST, iTransformer, Autoformer, and TimesNet use model implementations from THUML's [Time-Series-Library](https://github.com/thuml/Time-Series-Library).
- **One custom model**: LSTM uses the platform's custom PyTorch baseline implementation rather than a TSLib model implementation.

The platform also provides unified training and inference adaptation code for operational data integration, segment-based training, weight routing, and standardized invocation. TSLib is a model implementation library, not a participating model itself.

All eight models use standardization, the Adam optimizer, and MSE loss, with a maximum of 30 training epochs, early-stopping patience of 4, a learning rate of 0.001, and a random seed of 2026.

The TSLib-based implementations use upstream commit [thuml/Time-Series-Library@4e938a1767106324dd753b2a44832bf870a0252e](https://github.com/thuml/Time-Series-Library/commit/4e938a1767106324dd753b2a44832bf870a0252e), as confirmed by comparing Git object hashes for 368 upstream files. The training and inference adaptation code snapshot retained for this release is identified as <strong>PTSB-TSLIB-CODE-202612-v1</strong>. It contains 88 source and script files and has an overall SHA256 of `36909ec9ec7ca0c41746db291c868211621e5a2a9e19aca652184e86c3fb935e`. This snapshot supports verification that subsequent evaluations use the same adaptation code, preventing code changes from affecting result verification.

### 9.4 Implementation Versions for Per-Issue-Date Fitting

| Model | Implementation library | Version |
|---|---|---|
| ARIMA | [statsmodels](https://www.statsmodels.org/stable/index.html) | 0.14.6 |
| Prophet | [prophet](https://facebook.github.io/prophet/) | 1.5.0 |
| XGBoost | [xgboost](https://xgboost.readthedocs.io/) | 3.0.5 |
| LightGBM | [lightgbm](https://lightgbm.readthedocs.io/) | 3.3.5 |
| GBDT | [scikit-learn](https://scikit-learn.org/stable/) | 1.7.2 |

See [Appendix A](#appendix-a-model-version-summary) and the [model version index](../model_cards/index.md) for complete per-model configurations.

## 10. Evaluation Results

### 10.1 Results Overview

<strong>Time series foundation models rank at the top of all three leaderboards in this release.</strong> Chronos-3-Large-Cov ranks first for T+96, D+7, and D+40, with accuracies of 97.93%, 96.59%, and 93.71%, respectively.

Under the configurations used here, adding weather covariates to Chronos-3-Large improves accuracy over the no-covariate version by 0.05, 1.11, and 1.76 percentage points for T+96, D+7, and D+40, respectively. The corresponding improvements for Chronos-2 are 0.25, 0.66, and 1.80 percentage points, and those for TimesFM are 0.20, 0.88, and 1.26 percentage points. The effect of covariates varies by model and task and does not imply a consistent improvement for every model.

Statistical models, machine learning models, and deep time series networks perform differently across tasks. A complete comparison considers accuracy, MAE, RMSE, and weighted auxiliary metrics together rather than inferring overall predictive capability from a single metric.

### 10.2 Complete Leaderboards

#### Day-Ahead Load Curve Forecasting (T+96) Leaderboard


| Rank | Model | Parameters | Covariates | Model category | Accuracy | MAE / RMSE (MW) | Load-weighted | Evaluation date |
|:---:|:---|:---:|---|---|---:|---:|:---:|:---:|
| 1 | [Chronos-3-Large-Cov](../model_cards/PTSB-Chronos-3-Large-Cov-T96-v1.md) | 1.5B | Observed weather | Time series foundation model | 97.93% | 73.38 / 127.27 | 98.08% | 2026-12-10 |
| 2 | [Chronos-3-Large](../model_cards/PTSB-Chronos-3-Large-T96-v1.md) | 1.5B | None | Time series foundation model | 97.88% | 75.80 / 132.17 | 98.02% | 2026-12-10 |
| 3 | [Chronos-2-Cov](../model_cards/PTSB-Chronos-2-Cov-T96-v1.md) | 120M | Observed weather | Time series foundation model | 97.42% | 95.43 / 163.55 | 97.53% | 2026-12-10 |
| 4 | [TimesFM-3.0-Cov](../model_cards/PTSB-TimesFM-3.0-Cov-T96-v1.md) | 330M | Observed weather | Time series foundation model | 97.41% | 96.70 / 167.14 | 97.50% | 2026-12-12 |
| 5 | [TimesFM-3.0](../model_cards/PTSB-TimesFM-3.0-T96-v1.md) | 330M | None | Time series foundation model | 97.21% | 106.22 / 187.65 | 97.31% | 2026-12-11 |
| 6 | [Chronos-2](../model_cards/PTSB-Chronos-2-T96-v1.md) | 120M | None | Time series foundation model | 97.17% | 108.25 / 187.04 | 97.24% | 2026-12-11 |
| 7 | [PTSB-iTransformer-T96-v1](../model_cards/PTSB-iTransformer-T96-v1.md) | 116K | None | Deep time series network | 97.08% | 110.11 / 179.99 | 97.21% | 2026-12-11 |
| 8 | [PTSB-TimesNet-T96-v1](../model_cards/PTSB-TimesNet-T96-v1.md) | 9.8M | None | Deep time series network | 97.04% | 111.42 / 182.75 | 97.15% | 2026-12-10 |
| 9 | [Chronos-Bolt](../model_cards/PTSB-Chronos-Bolt-T96-v1.md) | 205M | None | Time series foundation model | 97.03% | 113.25 / 197.86 | 97.11% | 2026-12-10 |
| 10 | [PTSB-TSMixer-T96-v1](../model_cards/PTSB-TSMixer-T96-v1.md) | 238K | None | Deep time series network | 97.03% | 114.15 / 187.02 | 97.13% | 2026-12-10 |
| 11 | [PTSB-TiDE-T96-v1](../model_cards/PTSB-TiDE-T96-v1.md) | 382K | None | Deep time series network | 96.97% | 116.88 / 197.89 | 97.05% | 2026-12-11 |
| 12 | [PTSB-DLinear-T96-v1](../model_cards/PTSB-DLinear-T96-v1.md) | 129K | None | Deep time series network | 96.94% | 117.03 / 198.25 | 96.99% | 2026-12-10 |
| 13 | [PTSB-PatchTST-T96-v1](../model_cards/PTSB-PatchTST-T96-v1.md) | 904K | None | Deep time series network | 96.94% | 115.88 / 187.29 | 97.05% | 2026-12-11 |
| 14 | [PTSB-GBDT-Cov-T96-v1](../model_cards/PTSB-GBDT-Cov-T96-v1.md) | — | Observed weather | Machine learning | 96.88% | 116.29 / 190.39 | 96.95% | 2026-12-11 |
| 15 | [PTSB-LightGBM-Cov-T96-v1](../model_cards/PTSB-LightGBM-Cov-T96-v1.md) | — | Observed weather | Machine learning | 96.84% | 117.47 / 193.17 | 96.92% | 2026-12-11 |
| 16 | [Chronos-T5](../model_cards/PTSB-Chronos-T5-T96-v1.md) | 200M | None | Time series foundation model | 96.80% | 124.82 / 214.68 | 96.86% | 2026-12-11 |
| 17 | [PTSB-XGBoost-Cov-T96-v1](../model_cards/PTSB-XGBoost-Cov-T96-v1.md) | — | Observed weather | Machine learning | 96.77% | 120.30 / 199.33 | 96.85% | 2026-12-11 |
| 18 | [PTSB-GBDT-T96-v1](../model_cards/PTSB-GBDT-T96-v1.md) | — | None | Machine learning | 96.53% | 132.31 / 220.84 | 96.59% | 2026-12-11 |
| 19 | [PTSB-LightGBM-T96-v1](../model_cards/PTSB-LightGBM-T96-v1.md) | — | None | Machine learning | 96.44% | 135.46 / 226.40 | 96.50% | 2026-12-10 |
| 20 | [PTSB-XGBoost-T96-v1](../model_cards/PTSB-XGBoost-T96-v1.md) | — | None | Machine learning | 96.26% | 143.11 / 239.93 | 96.31% | 2026-12-10 |
| 21 | [PTSB-LSTM-T96-v1](../model_cards/PTSB-LSTM-T96-v1.md) | 57K | None | Deep time series network | 95.90% | 163.14 / 256.59 | 95.85% | 2026-12-10 |
| 22 | [PTSB-ARIMA-DAY-v1](../model_cards/PTSB-ARIMA-DAY-v1.md) | — | None | Statistical model | 95.68% | 167.26 / 271.63 | 95.63% | 2026-12-11 |
| 23 | [PTSB-Autoformer-T96-v1](../model_cards/PTSB-Autoformer-T96-v1.md) | 757K | None | Deep time series network | 93.25% | 259.01 / 393.81 | 93.28% | 2026-12-11 |
| 24 | [PTSB-Prophet-T96-v1](../model_cards/PTSB-Prophet-T96-v1.md) | — | None | Statistical model | 89.94% | 376.16 / 552.14 | 89.86% | 2026-12-11 |
| 25 | [PTSB-Prophet-Cov-T96-v1](../model_cards/PTSB-Prophet-Cov-T96-v1.md) | — | Observed weather + holidays | Statistical model | 89.60% | 393.51 / 577.23 | 89.45% | 2026-12-11 |

#### Week-Ahead Daily Electricity Forecasting (D+7) Leaderboard

| Rank | Model | Parameters | Covariates | Model category | Accuracy | MAE / RMSE (10,000 kWh) | Electricity-weighted | Evaluation date |
|:---:|:---|:---:|---|---|---:|---:|:---:|:---:|
| 1 | [Chronos-3-Large-Cov](../model_cards/PTSB-Chronos-3-Large-Cov-DAY-v1.md) | 1.5B | Observed weather | Time series foundation model | 96.59% | 247.20 / 434.54 | 96.70% | 2026-12-09 |
| 2 | [TimesFM-3.0-Cov](../model_cards/PTSB-TimesFM-3.0-Cov-DAY-v1.md) | 330M | Observed weather | Time series foundation model | 96.25% | 277.21 / 477.60 | 96.30% | 2026-12-08 |
| 3 | [Chronos-2-Cov](../model_cards/PTSB-Chronos-2-Cov-DAY-v1.md) | 120M | Observed weather | Time series foundation model | 95.98% | 305.12 / 507.19 | 96.00% | 2026-12-08 |
| 4 | [Chronos-3-Large](../model_cards/PTSB-Chronos-3-Large-DAY-v1.md) | 1.5B | None | Time series foundation model | 95.48% | 354.35 / 604.20 | 95.50% | 2026-12-09 |
| 5 | [TimesFM-3.0](../model_cards/PTSB-TimesFM-3.0-DAY-v1.md) | 330M | None | Time series foundation model | 95.37% | 364.30 / 621.55 | 95.34% | 2026-12-04 |
| 6 | [Chronos-2](../model_cards/PTSB-Chronos-2-DAY-v1.md) | 120M | None | Time series foundation model | 95.32% | 368.18 / 624.63 | 95.32% | 2026-12-04 |
| 7 | [Chronos-T5](../model_cards/PTSB-Chronos-T5-DAY-v1.md) | 200M | None | Time series foundation model | 95.01% | 394.86 / 665.04 | 94.95% | 2026-12-04 |
| 8 | [Chronos-Bolt](../model_cards/PTSB-Chronos-Bolt-DAY-v1.md) | 205M | None | Time series foundation model | 94.92% | 401.75 / 669.02 | 94.83% | 2026-12-04 |
| 9 | [PTSB-ARIMA-DAY-v1](../model_cards/PTSB-ARIMA-DAY-v1.md) | — | None | Statistical model | 94.81% | 410.60 / 692.61 | 94.66% | 2026-12-09 |
| 10 | [PTSB-Prophet-Cov-DAY-v1](../model_cards/PTSB-Prophet-Cov-DAY-v1.md) | — | Observed weather + holidays | Statistical model | 93.51% | 508.39 / 809.35 | 93.39% | 2026-12-08 |
| 11 | [PTSB-Prophet-DAY-v1](../model_cards/PTSB-Prophet-DAY-v1.md) | — | None | Statistical model | 93.11% | 551.04 / 882.38 | 92.95% | 2026-12-03 |
| 12 | [PTSB-LightGBM-Cov-DAY-v1](../model_cards/PTSB-LightGBM-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 91.49% | 678.08 / 1160.59 | 90.87% | 2026-12-08 |
| 13 | [PTSB-GBDT-Cov-DAY-v1](../model_cards/PTSB-GBDT-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 91.36% | 692.38 / 1201.59 | 90.72% | 2026-12-08 |
| 14 | [PTSB-PatchTST-DAY-v1](../model_cards/PTSB-PatchTST-DAY-v1.md) | 419K | None | Deep time series network | 91.34% | 655.77 / 1010.18 | 91.14% | 2026-12-05 |
| 15 | [PTSB-TiDE-DAY-v1](../model_cards/PTSB-TiDE-DAY-v1.md) | 78K | None | Deep time series network | 91.17% | 679.94 / 1074.08 | 90.81% | 2026-12-05 |
| 16 | [PTSB-XGBoost-Cov-DAY-v1](../model_cards/PTSB-XGBoost-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 91.13% | 716.09 / 1248.16 | 90.44% | 2026-12-08 |
| 17 | [PTSB-iTransformer-DAY-v1](../model_cards/PTSB-iTransformer-DAY-v1.md) | 76K | None | Deep time series network | 90.98% | 694.77 / 1057.22 | 90.64% | 2026-12-05 |
| 18 | [PTSB-LightGBM-DAY-v1](../model_cards/PTSB-LightGBM-DAY-v1.md) | — | None | Machine learning | 90.23% | 806.46 / 1357.07 | 89.34% | 2026-12-04 |
| 19 | [PTSB-GBDT-DAY-v1](../model_cards/PTSB-GBDT-DAY-v1.md) | — | None | Machine learning | 90.05% | 818.97 / 1383.54 | 89.18% | 2026-12-03 |
| 20 | [PTSB-DLinear-DAY-v1](../model_cards/PTSB-DLinear-DAY-v1.md) | 7.8K | None | Deep time series network | 90.03% | 814.17 / 1207.04 | 89.58% | 2026-12-05 |
| 21 | [PTSB-XGBoost-DAY-v1](../model_cards/PTSB-XGBoost-DAY-v1.md) | — | None | Machine learning | 89.95% | 827.56 / 1401.72 | 89.07% | 2026-12-04 |
| 22 | [PTSB-TimesNet-DAY-v1](../model_cards/PTSB-TimesNet-DAY-v1.md) | 9.7M | None | Deep time series network | 89.19% | 855.49 / 1362.03 | 88.20% | 2026-12-05 |
| 23 | [PTSB-Autoformer-DAY-v1](../model_cards/PTSB-Autoformer-DAY-v1.md) | 757K | None | Deep time series network | 88.41% | 922.82 / 1436.26 | 87.31% | 2026-12-05 |
| 24 | [PTSB-TSMixer-DAY-v1](../model_cards/PTSB-TSMixer-DAY-v1.md) | 29K | None | Deep time series network | 86.37% | 1170.90 / 1777.69 | 85.45% | 2026-12-05 |
| 25 | [PTSB-LSTM-DAY-v1](../model_cards/PTSB-LSTM-DAY-v1.md) | 53K | None | Deep time series network | 78.54% | 1999.85 / 2852.87 | 76.54% | 2026-12-05 |

#### Month-Ahead Daily Electricity Forecasting (D+40) Leaderboard

| Rank | Model | Parameters | Covariates | Model category | Accuracy | MAE / RMSE (10,000 kWh) | Electricity-weighted | Evaluation date |
|:---:|:---|:---:|---|---|---:|---:|:---:|:---:|
| 1 | [Chronos-3-Large-Cov](../model_cards/PTSB-Chronos-3-Large-Cov-DAY-v1.md) | 1.5B | Observed weather | Time series foundation model | 93.71% | 451.45 / 844.83 | 93.59% | 2026-12-09 |
| 2 | [TimesFM-3.0-Cov](../model_cards/PTSB-TimesFM-3.0-Cov-DAY-v1.md) | 330M | Observed weather | Time series foundation model | 93.08% | 502.11 / 891.72 | 92.91% | 2026-12-08 |
| 3 | [Chronos-2-Cov](../model_cards/PTSB-Chronos-2-Cov-DAY-v1.md) | 120M | Observed weather | Time series foundation model | 92.77% | 529.75 / 922.43 | 92.60% | 2026-12-08 |
| 4 | [Chronos-3-Large](../model_cards/PTSB-Chronos-3-Large-DAY-v1.md) | 1.5B | None | Time series foundation model | 91.95% | 610.87 / 1037.32 | 91.78% | 2026-12-09 |
| 5 | [TimesFM-3.0](../model_cards/PTSB-TimesFM-3.0-DAY-v1.md) | 330M | None | Time series foundation model | 91.82% | 634.89 / 1061.41 | 91.50% | 2026-12-04 |
| 6 | [Chronos-2](../model_cards/PTSB-Chronos-2-DAY-v1.md) | 120M | None | Time series foundation model | 90.97% | 706.60 / 1206.61 | 90.56% | 2026-12-04 |
| 7 | [Chronos-T5](../model_cards/PTSB-Chronos-T5-DAY-v1.md) | 200M | None | Time series foundation model | 90.49% | 747.17 / 1234.63 | 90.06% | 2026-12-04 |
| 8 | [PTSB-ARIMA-DAY-v1](../model_cards/PTSB-ARIMA-DAY-v1.md) | — | None | Statistical model | 90.47% | 744.11 / 1259.36 | 89.99% | 2026-12-04 |
| 9 | [Chronos-Bolt](../model_cards/PTSB-Chronos-Bolt-DAY-v1.md) | 205M | None | Time series foundation model | 90.34% | 752.54 / 1243.87 | 89.96% | 2026-12-04 |
| 10 | [PTSB-LightGBM-Cov-DAY-v1](../model_cards/PTSB-LightGBM-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 90.16% | 791.17 / 1293.95 | 89.46% | 2026-12-08 |
| 11 | [PTSB-GBDT-Cov-DAY-v1](../model_cards/PTSB-GBDT-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 90.15% | 795.07 / 1314.30 | 89.45% | 2026-12-08 |
| 12 | [PTSB-XGBoost-Cov-DAY-v1](../model_cards/PTSB-XGBoost-Cov-DAY-v1.md) | — | Observed weather | Machine learning | 90.02% | 812.29 / 1349.99 | 89.24% | 2026-12-08 |
| 13 | [PTSB-Prophet-Cov-DAY-v1](../model_cards/PTSB-Prophet-Cov-DAY-v1.md) | — | Observed weather + holidays | Statistical model | 89.64% | 810.81 / 1373.53 | 89.35% | 2026-12-08 |
| 14 | [PTSB-Prophet-DAY-v1](../model_cards/PTSB-Prophet-DAY-v1.md) | — | None | Statistical model | 88.96% | 875.03 / 1458.20 | 88.62% | 2026-12-03 |
| 15 | [PTSB-LightGBM-DAY-v1](../model_cards/PTSB-LightGBM-DAY-v1.md) | — | None | Machine learning | 88.72% | 939.69 / 1520.33 | 87.69% | 2026-12-04 |
| 16 | [PTSB-TiDE-DAY-v1](../model_cards/PTSB-TiDE-DAY-v1.md) | 78K | None | Deep time series network | 88.62% | 891.29 / 1417.46 | 87.90% | 2026-12-05 |
| 17 | [PTSB-GBDT-DAY-v1](../model_cards/PTSB-GBDT-DAY-v1.md) | — | None | Machine learning | 88.60% | 949.75 / 1534.32 | 87.59% | 2026-12-04 |
| 18 | [PTSB-XGBoost-DAY-v1](../model_cards/PTSB-XGBoost-DAY-v1.md) | — | None | Machine learning | 88.52% | 956.51 / 1554.07 | 87.50% | 2026-12-04 |
| 19 | [PTSB-PatchTST-DAY-v1](../model_cards/PTSB-PatchTST-DAY-v1.md) | 419K | None | Deep time series network | 88.28% | 921.82 / 1483.23 | 87.46% | 2026-12-05 |
| 20 | [PTSB-iTransformer-DAY-v1](../model_cards/PTSB-iTransformer-DAY-v1.md) | 76K | None | Deep time series network | 87.86% | 969.06 / 1524.33 | 86.90% | 2026-12-05 |
| 21 | [PTSB-TimesNet-DAY-v1](../model_cards/PTSB-TimesNet-DAY-v1.md) | 9.7M | None | Deep time series network | 87.06% | 1034.84 / 1610.70 | 85.85% | 2026-12-05 |
| 22 | [PTSB-Autoformer-DAY-v1](../model_cards/PTSB-Autoformer-DAY-v1.md) | 757K | None | Deep time series network | 86.52% | 1103.41 / 1692.91 | 85.14% | 2026-12-05 |
| 23 | [PTSB-DLinear-DAY-v1](../model_cards/PTSB-DLinear-DAY-v1.md) | 7.8K | None | Deep time series network | 85.53% | 1274.85 / 1903.36 | 84.38% | 2026-12-05 |
| 24 | [PTSB-TSMixer-DAY-v1](../model_cards/PTSB-TSMixer-DAY-v1.md) | 29K | None | Deep time series network | 83.00% | 1501.06 / 2239.36 | 81.78% | 2026-12-05 |
| 25 | [PTSB-LSTM-DAY-v1](../model_cards/PTSB-LSTM-DAY-v1.md) | 53K | None | Deep time series network | 78.74% | 1978.93 / 2823.29 | 76.82% | 2026-12-05 |

## 11. Limitations

1. Raw operational data, internally trained weights, point-level prediction details, and call logs are not publicly available at this stage. Public materials describe the benchmark design, model versions, and fixed results. Full recomputation and independent reproduction require authorized access to the corresponding data and artifacts.

2. This release focuses on load and electricity forecasting in 9 regions. Results must be revalidated before being extended to other regions or power-related tasks.
3. Covariate-enabled evaluation uses weather observations during the forecast horizon and therefore represents idealized weather information. It does not directly represent production accuracy using real weather forecasts.
4. The pretraining corpora of public pretrained models are not controlled by this benchmark, and their complete historical training data cannot be traced with certainty.
5. Training data, parameter counts, and computational costs differ across model categories; the leaderboard is not a controlled experiment.
6. These results reflect fixed model versions and experimental configurations. Changes to hyperparameters, training segments, or data coverage may change the scores.
7. Daily rolling windows overlap substantially. Sample and evaluation-point counts describe evaluation scale and do not represent equivalent numbers of independent statistical observations.
8. This release does not provide confidence intervals or statistical significance tests. Small score differences should not be interpreted as statistically significant differences.

## Appendix A: Model Version Summary

| Evaluation version | Category | Parameters | Tasks | Covariates | Training method | Key configuration |
|---|---|---:|---|---|---|---|
| [PTSB-Chronos-2-Cov-T96-v1](../model_cards/PTSB-Chronos-2-Cov-T96-v1.md) | Time series foundation model | 120M | T+96 | Observed weather | Zero-shot inference | Public pretrained weights · 8,192 input points used |
| [PTSB-Chronos-2-T96-v1](../model_cards/PTSB-Chronos-2-T96-v1.md) | Time series foundation model | 120M | T+96 | None | Zero-shot inference | Public pretrained weights · 8,192 input points used |
| [PTSB-Chronos-3-Large-Cov-T96-v1](../model_cards/PTSB-Chronos-3-Large-Cov-T96-v1.md) | Time series foundation model | 1.5B | T+96 | Observed weather | Zero-shot inference | Public pretrained weights · 32,768 input points used |
| [PTSB-Chronos-3-Large-T96-v1](../model_cards/PTSB-Chronos-3-Large-T96-v1.md) | Time series foundation model | 1.5B | T+96 | None | Zero-shot inference | Public pretrained weights · 32,768 input points used |
| [PTSB-Chronos-Bolt-T96-v1](../model_cards/PTSB-Chronos-Bolt-T96-v1.md) | Time series foundation model | 205M | T+96 | None | Zero-shot inference | Public pretrained weights · 2,048 input points used |
| [PTSB-Chronos-T5-T96-v1](../model_cards/PTSB-Chronos-T5-T96-v1.md) | Time series foundation model | 200M | T+96 | None | Zero-shot inference | Public pretrained weights · 512 input points used |
| [PTSB-TimesFM-3.0-Cov-T96-v1](../model_cards/PTSB-TimesFM-3.0-Cov-T96-v1.md) | Time series foundation model | 330M | T+96 | Observed weather | Zero-shot inference | Public pretrained weights · 2,048 input points used |
| [PTSB-TimesFM-3.0-T96-v1](../model_cards/PTSB-TimesFM-3.0-T96-v1.md) | Time series foundation model | 330M | T+96 | None | Zero-shot inference | Public pretrained weights · 2,048 input points used |
| [PTSB-GBDT-Cov-T96-v1](../model_cards/PTSB-GBDT-Cov-T96-v1.md) | Machine learning | — | T+96 | Observed weather | Per-issue-date fitting | 200 trees · depth 5 · full historical input (365 days × 96 points) |
| [PTSB-GBDT-T96-v1](../model_cards/PTSB-GBDT-T96-v1.md) | Machine learning | — | T+96 | None | Per-issue-date fitting | 200 trees · depth 5 · full historical input (365 days × 96 points) |
| [PTSB-LightGBM-Cov-T96-v1](../model_cards/PTSB-LightGBM-Cov-T96-v1.md) | Machine learning | — | T+96 | Observed weather | Per-issue-date fitting | 300 trees · depth 8 · full historical input (365 days × 96 points) |
| [PTSB-LightGBM-T96-v1](../model_cards/PTSB-LightGBM-T96-v1.md) | Machine learning | — | T+96 | None | Per-issue-date fitting | 300 trees · depth 8 · full historical input (365 days × 96 points) |
| [PTSB-XGBoost-Cov-T96-v1](../model_cards/PTSB-XGBoost-Cov-T96-v1.md) | Machine learning | — | T+96 | Observed weather | Per-issue-date fitting | 300 trees · depth 8 · full historical input (365 days × 96 points) |
| [PTSB-XGBoost-T96-v1](../model_cards/PTSB-XGBoost-T96-v1.md) | Machine learning | — | T+96 | None | Per-issue-date fitting | 300 trees · depth 8 · full historical input (365 days × 96 points) |
| [PTSB-Autoformer-T96-v1](../model_cards/PTSB-Autoformer-T96-v1.md) | Deep time series network | 757K | T+96 | None | Segment-based rolling training | Lightweight configuration · 336 input points used |
| [PTSB-DLinear-T96-v1](../model_cards/PTSB-DLinear-T96-v1.md) | Deep time series network | 129K | T+96 | None | Segment-based rolling training | Lightweight configuration · 672 input points used |
| [PTSB-LSTM-T96-v1](../model_cards/PTSB-LSTM-T96-v1.md) | Deep time series network | 57K | T+96 | None | Segment-based rolling training | Lightweight configuration · 336/672-point segment inputs |
| [PTSB-PatchTST-T96-v1](../model_cards/PTSB-PatchTST-T96-v1.md) | Deep time series network | 904K | T+96 | None | Segment-based rolling training | Lightweight configuration · 672 input points used |
| [PTSB-TSMixer-T96-v1](../model_cards/PTSB-TSMixer-T96-v1.md) | Deep time series network | 238K | T+96 | None | Segment-based rolling training | Lightweight configuration · 672 input points used |
| [PTSB-TiDE-T96-v1](../model_cards/PTSB-TiDE-T96-v1.md) | Deep time series network | 382K | T+96 | None | Segment-based rolling training | Lightweight configuration · 672 input points used |
| [PTSB-TimesNet-T96-v1](../model_cards/PTSB-TimesNet-T96-v1.md) | Deep time series network | 9.8M | T+96 | None | Segment-based rolling training | Lightweight configuration · 336 input points used |
| [PTSB-iTransformer-T96-v1](../model_cards/PTSB-iTransformer-T96-v1.md) | Deep time series network | 116K | T+96 | None | Segment-based rolling training | Lightweight configuration · 672 input points used |
| [PTSB-Prophet-Cov-T96-v1](../model_cards/PTSB-Prophet-Cov-T96-v1.md) | Statistical model | — | T+96 | Observed weather + holidays | Per-issue-date fitting | Holidays + weather exogenous variables · full historical input (365 days × 96 points) |
| [PTSB-Prophet-T96-v1](../model_cards/PTSB-Prophet-T96-v1.md) | Statistical model | — | T+96 | None | Per-issue-date fitting | Yearly/weekly/daily seasonality · full historical input (365 days × 96 points) |
| [PTSB-Chronos-2-Cov-DAY-v1](../model_cards/PTSB-Chronos-2-Cov-DAY-v1.md) | Time series foundation model | 120M | D+7, D+40 | Observed weather | Zero-shot inference | Public pretrained weights · 365 daily input values |
| [PTSB-Chronos-2-DAY-v1](../model_cards/PTSB-Chronos-2-DAY-v1.md) | Time series foundation model | 120M | D+7, D+40 | None | Zero-shot inference | Public pretrained weights · 365 daily input values |
| [PTSB-Chronos-3-Large-Cov-DAY-v1](../model_cards/PTSB-Chronos-3-Large-Cov-DAY-v1.md) | Time series foundation model | 1.5B | D+7, D+40 | Observed weather | Zero-shot inference | Public pretrained weights · 365 daily input values |
| [PTSB-Chronos-3-Large-DAY-v1](../model_cards/PTSB-Chronos-3-Large-DAY-v1.md) | Time series foundation model | 1.5B | D+7, D+40 | None | Zero-shot inference | Public pretrained weights · 365 daily input values |
| [PTSB-Chronos-Bolt-DAY-v1](../model_cards/PTSB-Chronos-Bolt-DAY-v1.md) | Time series foundation model | 205M | D+7, D+40 | None | Zero-shot inference | Public pretrained weights · 365 daily input values |
| [PTSB-Chronos-T5-DAY-v1](../model_cards/PTSB-Chronos-T5-DAY-v1.md) | Time series foundation model | 200M | D+7, D+40 | None | Zero-shot inference | Public pretrained weights · 365 daily input values |
| [PTSB-TimesFM-3.0-Cov-DAY-v1](../model_cards/PTSB-TimesFM-3.0-Cov-DAY-v1.md) | Time series foundation model | 330M | D+7, D+40 | Observed weather | Zero-shot inference | Public pretrained weights · 365 daily input values |
| [PTSB-TimesFM-3.0-DAY-v1](../model_cards/PTSB-TimesFM-3.0-DAY-v1.md) | Time series foundation model | 330M | D+7, D+40 | None | Zero-shot inference | Public pretrained weights · 365 daily input values |
| [PTSB-GBDT-Cov-DAY-v1](../model_cards/PTSB-GBDT-Cov-DAY-v1.md) | Machine learning | — | D+7, D+40 | Observed weather | Per-issue-date fitting | 200 trees · depth 5 · full historical input |
| [PTSB-GBDT-DAY-v1](../model_cards/PTSB-GBDT-DAY-v1.md) | Machine learning | — | D+7, D+40 | None | Per-issue-date fitting | 200 trees · depth 5 · full historical input |
| [PTSB-LightGBM-Cov-DAY-v1](../model_cards/PTSB-LightGBM-Cov-DAY-v1.md) | Machine learning | — | D+7, D+40 | Observed weather | Per-issue-date fitting | 300 trees · depth 8 · full historical input |
| [PTSB-LightGBM-DAY-v1](../model_cards/PTSB-LightGBM-DAY-v1.md) | Machine learning | — | D+7, D+40 | None | Per-issue-date fitting | 300 trees · depth 8 · full historical input |
| [PTSB-XGBoost-Cov-DAY-v1](../model_cards/PTSB-XGBoost-Cov-DAY-v1.md) | Machine learning | — | D+7, D+40 | Observed weather | Per-issue-date fitting | 300 trees · depth 8 · full historical input |
| [PTSB-XGBoost-DAY-v1](../model_cards/PTSB-XGBoost-DAY-v1.md) | Machine learning | — | D+7, D+40 | None | Per-issue-date fitting | 300 trees · depth 8 · full historical input |
| [PTSB-Autoformer-DAY-v1](../model_cards/PTSB-Autoformer-DAY-v1.md) | Deep time series network | 757K | D+7, D+40 | None | Segment-based rolling training | Lightweight configuration · 96 input points used |
| [PTSB-DLinear-DAY-v1](../model_cards/PTSB-DLinear-DAY-v1.md) | Deep time series network | 7.8K | D+7, D+40 | None | Segment-based rolling training | Lightweight configuration · 96 input points used |
| [PTSB-LSTM-DAY-v1](../model_cards/PTSB-LSTM-DAY-v1.md) | Deep time series network | 53K | D+7, D+40 | None | Segment-based rolling training | Lightweight configuration · 96 input points used |
| [PTSB-PatchTST-DAY-v1](../model_cards/PTSB-PatchTST-DAY-v1.md) | Deep time series network | 419K | D+7, D+40 | None | Segment-based rolling training | Lightweight configuration · 96 input points used |
| [PTSB-TSMixer-DAY-v1](../model_cards/PTSB-TSMixer-DAY-v1.md) | Deep time series network | 29K | D+7, D+40 | None | Segment-based rolling training | Lightweight configuration · 96 input points used |
| [PTSB-TiDE-DAY-v1](../model_cards/PTSB-TiDE-DAY-v1.md) | Deep time series network | 78K | D+7, D+40 | None | Segment-based rolling training | Lightweight configuration · 96 input points used |
| [PTSB-TimesNet-DAY-v1](../model_cards/PTSB-TimesNet-DAY-v1.md) | Deep time series network | 9.7M | D+7, D+40 | None | Segment-based rolling training | Lightweight configuration · 96 input points used |
| [PTSB-iTransformer-DAY-v1](../model_cards/PTSB-iTransformer-DAY-v1.md) | Deep time series network | 76K | D+7, D+40 | None | Segment-based rolling training | Lightweight configuration · 96 input points used |
| [PTSB-ARIMA-DAY-v1](../model_cards/PTSB-ARIMA-DAY-v1.md) | Statistical model | — | D+7, D+40, T+96 | None | Per-issue-date fitting | Fixed order (2,1,2) · full historical input |
| [PTSB-Prophet-Cov-DAY-v1](../model_cards/PTSB-Prophet-Cov-DAY-v1.md) | Statistical model | — | D+7, D+40 | Observed weather + holidays | Per-issue-date fitting | Holidays + weather exogenous variables · full historical input |
| [PTSB-Prophet-DAY-v1](../model_cards/PTSB-Prophet-DAY-v1.md) | Statistical model | — | D+7, D+40 | None | Per-issue-date fitting | Yearly/weekly/daily seasonality · full historical input |

## Appendix B: Internal Weight Manifest Summary

The public manifests list only artifacts for the nine scored leaderboard regions. Each daily-electricity manifest contains 63 artifacts, and each T+96 manifest contains 27, totaling 720 scored-region artifacts across 16 manifests. The 24 additional non-scored T+96 training artifacts are retained under controlled access and are excluded from the public scored-region manifests and leaderboard sample counts. A review of the original evaluation records confirms that each of the eight internally trained T+96 models has 6,975 calls and nine scored regions, with no aggregate-series region in the regional statistics.

| Evaluation version | Training segments | Weight files | Verified files | Manifest |
|---|---:|---:|---:|---|
| PTSB-LSTM-DAY-v1 | 7 | 63 | 63 | [JSON](../manifests/weights/PTSB-LSTM-DAY-v1.json) |
| PTSB-DLinear-DAY-v1 | 7 | 63 | 63 | [JSON](../manifests/weights/PTSB-DLinear-DAY-v1.json) |
| PTSB-TSMixer-DAY-v1 | 7 | 63 | 63 | [JSON](../manifests/weights/PTSB-TSMixer-DAY-v1.json) |
| PTSB-TiDE-DAY-v1 | 7 | 63 | 63 | [JSON](../manifests/weights/PTSB-TiDE-DAY-v1.json) |
| PTSB-PatchTST-DAY-v1 | 7 | 63 | 63 | [JSON](../manifests/weights/PTSB-PatchTST-DAY-v1.json) |
| PTSB-iTransformer-DAY-v1 | 7 | 63 | 63 | [JSON](../manifests/weights/PTSB-iTransformer-DAY-v1.json) |
| PTSB-Autoformer-DAY-v1 | 7 | 63 | 63 | [JSON](../manifests/weights/PTSB-Autoformer-DAY-v1.json) |
| PTSB-TimesNet-DAY-v1 | 7 | 63 | 63 | [JSON](../manifests/weights/PTSB-TimesNet-DAY-v1.json) |
| PTSB-LSTM-T96-v1 | 3 | 27 | 27 | [JSON](../manifests/weights/PTSB-LSTM-T96-v1.json) |
| PTSB-DLinear-T96-v1 | 3 | 27 | 27 | [JSON](../manifests/weights/PTSB-DLinear-T96-v1.json) |
| PTSB-TSMixer-T96-v1 | 3 | 27 | 27 | [JSON](../manifests/weights/PTSB-TSMixer-T96-v1.json) |
| PTSB-TiDE-T96-v1 | 3 | 27 | 27 | [JSON](../manifests/weights/PTSB-TiDE-T96-v1.json) |
| PTSB-PatchTST-T96-v1 | 3 | 27 | 27 | [JSON](../manifests/weights/PTSB-PatchTST-T96-v1.json) |
| PTSB-iTransformer-T96-v1 | 3 | 27 | 27 | [JSON](../manifests/weights/PTSB-iTransformer-T96-v1.json) |
| PTSB-Autoformer-T96-v1 | 3 | 27 | 27 | [JSON](../manifests/weights/PTSB-Autoformer-T96-v1.json) |
| PTSB-TimesNet-T96-v1 | 3 | 27 | 27 | [JSON](../manifests/weights/PTSB-TimesNet-T96-v1.json) |

## Appendix C: Evaluation Call Example

The following day-ahead load curve (T+96) example illustrates the field structure and scoring process for one evaluation call. The values are constructed for demonstration purposes only and do not represent a real sample or actual evaluation result. The field structure is consistent with the current evaluation service interface.

<strong>Step 1: The system issues a task.</strong> The evaluation system sends a standardized request envelope to the model service, as shown below.

```jsonc
// Request: evaluation system → model service (POST /predict)
{
  "taskId": "eval_run_66900",          // Evaluation run identifier
  "taskType": "01",                    // Task type code (day-ahead = 01)
  "modelId": "TSLIB_LSTM_96_V1",       // Model invocation identifier
  "scenario": "01",                    // Scenario code (96-point load curve)
  "resultUrl": "",                     // Result callback URL (empty for synchronous evaluation)
  "sceneTags": [],                     // Scene tags for text-guided models (empty in this evaluation)
  "inputData": [{
    "jobFlag": "DEMO_20260301_REGION_B",  // Sample identifier (region code_issue date_region; returned unchanged)
    "orgNo": "ORG_DEMO",                  // Region code
    "predictPeriod": "01",
    "startFcTime": "202603020000",     // Forecast interval start: 00:00 on the day after the issue date
    "endFcTime":   "202603022345",     // Forecast interval end: 23:45 on the same day
    "columeNames": ["time", "load", "temperature", "humidity"],
                                       // Column declarations: time, load, temperature, humidity
    "data": [
      ["202503020000", "1023.5", "8.2", "61"],
      ["202503020015", "1017.8", "8.1", "62"],
      // … Historical rows: 365 days × 96 points through the issue date, with contemporaneous weather observations …
      ["202603012345", "1210.6", "9.1", "58"],
      ["202603020000", "",       "9.3", "57"],
      ["202603020015", "",       "9.2", "58"]
      // … Forecast-horizon rows: load left blank, with contemporaneous weather observations …
    ]
  }]
}
```

<strong>Step 2: The model returns predictions.</strong> The model service returns predictions for each sample, as shown below.

```jsonc
// Response: model service → evaluation system
{
  "code": 200,
  "message": "success",
  "data": {
    "code": 200,
    "result": [{
      "sampleId": "DEMO_20260301_REGION_B",   // Matches the request
      "jobFlag":  "DEMO_20260301_REGION_B",
      "orgNo": "ORG_DEMO",
      "data": [
        { "time": "202603020000", "value": 1052.4 },
        { "time": "202603020015", "value": 1044.9 }
        // … 96 forecast points in total …
      ]
    }]
  }
}
```

<strong>Step 3: Point-level scoring.</strong> The evaluation system scores each point against the ground truth, producing the following results.

| Time | Prediction (MW) | Ground truth (MW) | Point-level accuracy |
|:---|---:|---:|---:|
| 00:00 | 1052.4 | 1048.2 | 99.60% |
| 00:15 | 1044.9 | 1053.6 | 99.17% |
| … | … | … | … |
| <strong>This sample (96-point average)</strong> | | | <strong>97.42%</strong> |

## Appendix D: Versioning and Integrity

The benchmark version is v1.0.0. Leaderboards are archived by evaluation round, with this release archived under December 2026 and its fixed results located in `results/2026-12/`. Subsequent evaluations use separate round directories and do not overwrite historical results. Model versions, configurations, and artifact manifests are located in `model_cards/`, `configs/`, and `manifests/`.

All files in the public materials are recorded in `SHA256SUMS`. Run the following command to validate model cards, configurations, leaderboards, artifact manifests, relative links, and file fingerprints:

```bash
python tools/validate_release.py
```
