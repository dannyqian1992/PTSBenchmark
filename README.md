# PTSBenchmark

**Power Time Series Benchmark**

Version: [v1.0.0](CHANGELOG.md)

[中文](README.zh-CN.md) · [Technical Report](docs/technical-report.md) · [Model Cards](model_cards/index.md) · [Leaderboards](results/2026-12/README.md) · [Examples](examples/README.md)

PTSBenchmark is an evaluation benchmark for power time series data. This release focuses on the predictive capability of time series forecasting models and includes day-ahead load curve forecasting (T+96), week-ahead daily electricity forecasting (D+7), and month-ahead daily electricity forecasting (D+40), covering statistical models, machine learning models, deep time series networks, and time series foundation models.

The benchmark uses region × issue date as its sample unit and organizes forecasting and scoring through daily rolling evaluation. Accuracy is the primary metric, supplemented by MAE, RMSE, and load-/electricity-weighted accuracy. This release contains 49 evaluated model versions, 75 leaderboard entries, 5 public pretrained weight identities, and 16 internal weight manifests.

## Benchmark Composition

The benchmark consists of three parts:

- **Evaluation tasks** define the forecast target, operating practice, forecast horizon, and sample unit.
- **Evaluation data** provide model inputs and ground truth, constructed through defined data scopes and slicing rules.
- **The evaluation protocol** standardizes inputs and outputs, training and evaluation windows, covariates, metrics, ranking, and failure handling.

Benchmark versions and evaluation rounds are managed separately. Published benchmark versions retain fixed data and protocols; new models enter through new evaluation rounds without overwriting historical results.

## Evaluation Tasks

The three tasks are derived from day-ahead dispatch, week-ahead planning, and month-ahead planning in power operations. Together, they cover three representative forecasting horizons and evaluate model performance across different forecast targets, horizons, and data granularities.

Each task uses **region × forecast issue date** as its sample unit, with models forecasting each region independently. Historical input through the issue date includes the issue date itself. Each model truncates that input according to its own context window.

| Task | Historical input provided by platform | Forecast target | Business scenario |
|---|---|---|---|
| Day-ahead load curve forecasting (T+96) | 365 days × 96 points through the issue date | 96 load points for the following day | Day-ahead dispatch |
| Week-ahead daily electricity forecasting (D+7) | Daily values covering 365 days through the issue date | Daily electricity for the next 7 days | Week-ahead planning |
| Month-ahead daily electricity forecasting (D+40) | Daily values covering 365 days through the issue date | Daily electricity for the next 40 days | Month-ahead planning |

For issue date D, T+96 forecasts the 96-point curve for D+1, D+7 forecasts D+1 through D+7, and D+40 forecasts D+1 through D+40.

Each sample pairs one region with one issue date and contains both the model input and the ground truth required for scoring. Samples roll forward daily, so adjacent evaluation windows overlap and should not be interpreted as fully independent observations. The number of samples per model is calculated as `issue dates × 9`, and evaluation points as `samples × forecast points per sample`.

## Evaluation Data

### Operational Data in This Release

This release uses customer-side electricity consumption and dispatch load, both covering 9 regions. Customer-side daily electricity covers 2019-01-01 through 2026-06-22; dispatch load consists of 96-point daily curves covering 2019-01-01 through 2026-10-11.

The load curve task uses dispatch load at 15-minute resolution, while the daily electricity tasks use daily customer-side consumption. Models forecast each regional sequence separately, and the main leaderboard does not implicitly mix different business dimensions or parallel sequences.

### Evaluation Set Construction

The evaluation set selects regions, historical intervals, issue dates, target intervals, and associated weather data according to task definitions and slicing rules. Daily electricity tasks use daily sequences, while T+96 uses 96-point curves for historical inputs and targets.

Each issue-date slice contains both model input and ground truth: historical input extends through the issue date, and the target begins on D+1. D+7 retains 7 daily points, D+40 retains 40 daily points, and T+96 retains the 96 points for the following day. Daily rolling creates samples across seasons and years.

### Actual Evaluation Windows

The evaluation windows are 2024-02-05 through 2026-03-20 for T+96, 2020-02-03 through 2026-06-16 for D+7, and 2020-01-20 through 2026-05-13 for D+40. Each task uses only the slices required for its window; the source data range is not the actual evaluation range.

### Weather Covariates

Source weather data include observed temperature, humidity, rainfall, and wind speed. Covariate fields and processing methods differ across models and are recorded in the model cards.

Covariate-enabled evaluation uses observed weather during the forecast horizon, representing idealized weather information rather than production accuracy using real weather forecasts. Except for these observations, all input data are limited to information available through the issue date; configurations without covariates receive no forecast-horizon weather data.

## Evaluation Protocol

The evaluation protocol standardizes model responses and result evaluation so that models produce comparable scores under the same task and data conditions.

### Regional Evaluation and Input/Output

Evaluation is organized separately by region, with independent historical inputs and forecast targets. The primary metric is calculated for each region × issue-date sample and then equally averaged across samples; aggregated regional load or electricity does not replace region-specific scoring. Load-/electricity-weighted accuracy is calculated separately as an auxiliary metric.

Models truncate inputs to their own context windows and return complete prediction sequences: 96 points for T+96, 7 daily points for D+7, and 40 daily points for D+40. An incorrect point count or a call timeout is marked as a failed response.

### Covariates and Weather Time Conventions

Configurations with and without covariates are recorded as separate model versions. Covariate-enabled evaluation uses observed weather during the forecast horizon; configurations without covariates receive no forecast-horizon weather data. All other inputs are limited to information available through the issue date.

### Training and Evaluation Windows

Annual training segments are divided by issue year. Deep time series networks use weights with a January 1 cutoff for the corresponding year, trained only on earlier data. The daily electricity tasks have 7 training segments and T+96 has 3. Statistical and machine learning models are fitted for each issue date instead of using these segmented weights.

### Metrics and Response Rules

Accuracy is the primary metric, supplemented by MAE, RMSE, and load-/electricity-weighted accuracy. Points with zero or missing ground truth are excluded, failed samples receive zero accuracy in the average, and rankings use unrounded scores.

## Model Training and Inference

The four model categories use different training and inference mechanisms under the same task construction and input constraints:

- **Statistical models** are fitted separately for each issue date using the history available at that time. ARIMA uses a fixed order, while Prophet additionally configures seasonality, holidays, and optional weather exogenous variables.
- **Machine learning models** construct features and train tree models for each issue date. Tree counts, depths, and covariate settings are recorded in the model versions.
- **Deep time series networks** use segment-based training and frozen inference. Issue dates are routed to annual training cutoffs: 3 segments for T+96 and 7 for the daily electricity tasks. Weights are not updated during inference.
- **Time series foundation models** use public pretrained weights for zero-shot inference without additional training on the benchmark data.

Training data sources, model sizes, and computational costs differ across models. Pretraining corpora of public pretrained models are not controlled by this benchmark. The leaderboard is therefore not a controlled comparison using identical training data and model sizes.

## Evaluation Workflow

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

Data slices and evaluation protocols define the benchmark content, while model versions identify the exact evaluated artifacts. Evaluation tasks drive training or inference, and scores are archived with model cards and artifact manifests.

## Metrics and Ranking Rules

Let $i$ denote a sample, $t$ a valid evaluation point, $n_i$ the number of valid points, $N$ the total number of samples, $y_{it}$ the ground truth, and $\hat y_{it}$ the prediction.

### Accuracy

Point-level accuracy:

$$
a_{it}=\max\left(0,1-\frac{|\hat y_{it}-y_{it}|}{|y_{it}|}\right)
$$

Sample accuracy and leaderboard accuracy:

$$
A_i=\frac{1}{n_i}\sum_{t=1}^{n_i}a_{it},\qquad A=\frac{1}{N}\sum_{i=1}^{N}A_i
$$

Accuracy is displayed as a percentage, with higher values preferred.

### MAE

$$
MAE_i=\frac{1}{n_i}\sum_{t=1}^{n_i}|\hat y_{it}-y_{it}|,\qquad MAE=\frac{1}{N}\sum_{i=1}^{N}MAE_i
$$

MAE reflects mean absolute error magnitude, with lower values preferred.

### RMSE

$$
RMSE_i=\sqrt{\frac{1}{n_i}\sum_{t=1}^{n_i}(\hat y_{it}-y_{it})^2},\qquad RMSE=\frac{1}{N}\sum_{i=1}^{N}RMSE_i
$$

RMSE assigns greater weight to larger errors, with lower values preferred. MAE and RMSE use MW for T+96 and 10,000 kWh for the daily electricity tasks.

### Load-/Electricity-Weighted Accuracy

Let $w_r$ be the average actual load or electricity consumption of region $r$, and $A_r$ its regional accuracy. Regional accuracies are weighted as follows:

$$
A_w=\frac{\sum_r w_rA_r}{\sum_r w_r}
$$

The main leaderboard uses equally weighted regional samples, while weighted accuracy reflects differences in regional scale as an auxiliary metric.

### Invalid Points, Failed Samples, and Ranking

Points with zero or missing ground truth are excluded from accuracy, MAE, and RMSE aggregation. Models must return every required point. An incorrect point count or a call timeout is marked as a failed response, and that sample's accuracy is counted as zero in the average. MAE and RMSE are calculated only from successfully returned, valid prediction–ground-truth pairs; no zero error is fabricated for failed samples. Accordingly, $N$ in the accuracy formula includes failed samples, whereas $N$ in the MAE and RMSE formulas includes only samples with valid error points. Rankings use unrounded scores.

## Model Versions and Experimental Configurations

| Model category | Participating models | Training or inference |
|---|---|---|
| Statistical models | ARIMA, Prophet (with/without covariates) | Fitted for each issue date |
| Machine learning models | XGBoost, LightGBM, GBDT (each with/without covariates) | Trained for each issue date |
| Deep time series networks | LSTM, DLinear, TSMixer, TiDE, PatchTST, iTransformer, Autoformer, TimesNet | Segment-based training with issue-date weight routing |
| Time series foundation models | Chronos-3-Large, Chronos-2, TimesFM-3.0 (each with/without covariates), Chronos-Bolt, Chronos-T5 | Zero-shot inference with fixed pretrained weights |

LSTM uses a custom PyTorch baseline implementation. The other seven deep time series architectures use implementations from THUML's Time-Series-Library at a recorded upstream commit.

Public pretrained models are identified by official repositories and revisions, covering 5 public weight identities. Internally trained models are identified by code snapshots, training configurations, and 16 weight manifests containing 720 verified scored-region weight entries. Per-period fitted models are identified by implementation libraries, versions, parameters, and fitting protocols.

A model card is the structured record of a specific evaluated model version. It records the implementation, parameter count, covariates, training configuration, weights or fitting protocol, and corresponding results. The [model version index](model_cards/index.md) contains all 49 model cards.

## Evaluation Results

The current evaluation round was completed in December 2026, with evaluations dated December 3–12, 2026.

| Task | Issue dates | Samples per model | Evaluation points per model | Leading model | Accuracy |
|---|---:|---:|---:|---|---:|
| Day-ahead load curve forecasting (T+96) | 775 | 6,975 | 669,600 | Chronos-3-Large-Cov | 97.93% |
| Week-ahead daily electricity forecasting (D+7) | 2,359 | 21,231 | 148,617 | Chronos-3-Large-Cov | 96.59% |
| Month-ahead daily electricity forecasting (D+40) | 2,326 | 20,934 | 837,360 | Chronos-3-Large-Cov | 93.71% |

Time series foundation models lead all three tasks in this round. Under the current configuration, adding weather covariates to Chronos-3-Large improves accuracy over its no-covariate version by 0.05, 1.11, and 1.76 percentage points for T+96, D+7, and D+40, respectively. These differences apply only to the recorded model versions and configurations and do not imply a consistent improvement for every model.

[View all 75 results](results/2026-12/README.md) · [Evaluation round index](results/README.md)

## Examples

`request.json` illustrates the request structure. The response examples correspond to the three evaluation tasks:

| Task | Example | Prediction points |
|---|---|---:|
| Day-ahead load curve forecasting (T+96) | [response.json](examples/response.json) | 96 |
| Week-ahead daily electricity forecasting (D+7) | [response-d7.json](examples/response-d7.json) | 7 |
| Month-ahead daily electricity forecasting (D+40) | [response-d40.json](examples/response-d40.json) | 40 |

[Request example](examples/request.json) · [Example guide](examples/README.md)

All example values are constructed for demonstration purposes and do not represent real samples or actual evaluation results.

## Data Availability and Anonymization

Raw operational data, point-level details, internal trained weights, and internal code files are not publicly available at this stage. Public materials describe the benchmark design, model versions, fixed results, and artifact identities; they are not a directly executable reproduction package.

Machine-readable records are organized by material type: `benchmark/` contains task and metric definitions, `configs/` contains evaluated model versions and key settings, `examples/` illustrates the interface, and `manifests/` contains artifact identities. These records support inspection and automated consistency checks and are not an export of the production evaluation system.

Region identifiers and weight file paths in public manifests are pseudonymized aliases (`R01—R09`). Actual identifiers are retained under controlled access. Weight counts, byte sizes, and SHA256 hashes are preserved.

## Repository Contents

| Location | Contents |
|---|---|
| [benchmark/](benchmark/) | Machine-readable benchmark, task, and metric definitions |
| [docs/](docs/) | English and Chinese technical reports |
| [model_cards/](model_cards/) | English and Chinese model cards and version indexes |
| [configs/](configs/) | Machine-readable model configurations with English codes and bilingual labels |
| [manifests/](manifests/) | Model, weight, code, and environment artifact manifests |
| [results/](results/) | Markdown leaderboards and CSV results archived by evaluation round |
| [examples/](examples/) | Synthetic request and complete prediction response examples |
| [tools/](tools/) | Release validation script |
| [SHA256SUMS](SHA256SUMS) | Release file integrity manifest |

## Validation

Run the release checks after modifying any public material:

```bash
python tools/validate_release.py
```

The checks cover model cards, configurations, bilingual labels, leaderboard consistency, relative links, artifact manifests, anonymized identifiers, example point counts, and file fingerprints. They validate the consistency and integrity of the public materials rather than recomputing model scores.

## Version and License

- [Version history](CHANGELOG.md)
- Documentation, model cards, and leaderboard materials: [Creative Commons Attribution 4.0 International](LICENSE-docs)
- Validation scripts and public code: [Apache License 2.0](LICENSE)
