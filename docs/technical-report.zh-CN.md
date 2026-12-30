# PTSBenchmark（v1.0.0）技术报告

<strong>Power Time Series Benchmark · v1.0.0</strong>

[English](technical-report.md)

## 目录

- [摘要](#摘要)
- [1. 引言](#1-引言)
- [2. 评测基准构成](#2-评测基准构成)
- [3. 评测任务](#3-评测任务)
- [4. 评测数据](#4-评测数据)
- [5. 评测协议](#5-评测协议)
- [6. 模型训练与推理方式](#6-模型训练与推理方式)
- [7. 评测流程](#7-评测流程)
- [8. 指标与排名规则](#8-指标与排名规则)
- [9. 模型版本与实验配置](#9-模型版本与实验配置)
- [10. 评测结果](#10-评测结果)
- [11. 局限性](#11-局限性)
- 附录
  - [附录A：模型版本汇总](#附录a模型版本汇总)
  - [附录B：内部权重清单摘要](#附录b内部权重清单摘要)
  - [附录C：评测调用样例](#附录c评测调用样例)
  - [附录D：版本与完整性](#附录d版本与完整性)

## 摘要

PTSBenchmark是面向电力时序数据的评测基准。本版本聚焦时序预测模型的预测能力，包含日前负荷曲线预测（T+96）、周前日电量预测（D+7）和月度日电量预测（D+40）三类任务，覆盖统计模型、机器学习模型、深度时序网络和时序基础模型。

基准以“地区×开展日”为样本单元，采用逐日滚动方式组织预测和评分。主指标为准确率，辅助指标为MAE、RMSE及负荷／电量加权准确率。本次发布包含49个模型评测版本、75条榜单成绩、5组公开预训练权重标识和16组内部训练权重清单。

## 1. 引言

电力负荷与电量预测是电网运行、电力交易和需求侧管理的基础环节。不同模型在输入长度、训练方式、协变量使用和推理成本方面存在差异，模型能力需要在明确的任务与数据处理口径下比较。

PTSBenchmark以真实电力业务数据为基础，参照真实电力业务场景，通过统一的任务切分、输入约束和评分口径，比较各类模型的端到端表现，为不同技术路线的能力评估和选型应用提供参考。本版本聚焦预测任务，评价内容包括历史趋势与周期建模、不同预测期的外推能力，以及气象协变量对预测结果的影响。

榜单成绩反映特定模型版本及其训练、推理配置在本基准上的表现，不代表同一模型架构的全部实现，也不构成同训练数据、同模型规模条件下的严格控制变量比较。

## 2. 评测基准构成

评测基准由<strong>评测任务、评测数据和评测协议</strong>组成，用于确定模型在什么任务上、使用哪些样本、按照什么规则接受评价。

- <strong>评测任务</strong>从实际业务场景出发，规定预测对象、开展方式、预测周期和样本单元。本版本设置T+96、D+7和D+40三类任务。

- <strong>评测数据</strong>提供模型输入及用于评分的真实值。各任务按照确定的数据范围和切片规则构造评测集，并以“地区×开展日”组织样本。

- <strong>评测协议</strong>统一模型输入内容、预测期、输出格式、训练与评测窗口、协变量及气象时间口径、指标聚合、排名和失败处理规则。

PTSBenchmark同时提供运行平台，承担基准配置、模型接入、任务调度、调用记录、指标计算和榜单服务。基准版本与平台版本分别管理，本报告中的“平台”特指该执行环境。

模型实际上下文和网络参数属于模型版本配置，任务分块、并发及资源分配属于运行配置。模型版本标识参评对象，评测运行记录具体执行过程。基准版本、模型版本与运行记录共同支撑成绩追溯。


## 3. 评测任务

本版本从实际业务场景出发，设置三类评测任务：<strong>日前负荷曲线预测（T+96）、周前日电量预测（D+7）和月度日电量预测（D+40）</strong>，分别对应日前调度、周前安排和月度计划。

三类任务均在评测期内逐日滚动。开展日为D日时，T+96预测D+1日00:00—23:45的96个负荷点，D+7预测D+1日至D+7日逐日电量，D+40预测D+1日至D+40日逐日电量。截至开展日的历史输入包含开展日当天。

下表列出各任务的历史输入和预测目标。开展日由任务的数据切片规则和实际评测窗口确定，具体数据构造见第4章。每个开展日包含9个地区，每模型样本数按“开展日×9”计算；每个样本分别包含96、7或40个预测点，评价点数按“样本数×每样本预测点数”计算。

| 任务 | 平台历史输入 | 预测目标 | 开展日 | 每模型样本数 | 每模型评价点 |
|---|---|---|---:|---:|---:|
| T+96 | 截至开展日365天×96点，共35040点 | 次日96点负荷曲线 | 775 | 6975 | 669600 |
| D+7 | 截至开展日365天逐日值 | 未来7天逐日电量 | 2359 | 21231 | 148617 |
| D+40 | 截至开展日365天逐日值 | 未来40天逐日电量 | 2326 | 20934 | 837360 |

具体计算为：

- T+96：775×9=6975个样本，6975×96=669600个评价点；
- D+7：2359×9=21231个样本，21231×7=148617个评价点；
- D+40：2326×9=20934个样本，20934×40=837360个评价点。

平台历史输入长度与模型实际上下文分别记录。模型可按自身结构截取输入，实际使用长度见各模型卡。跨年评测覆盖春节、迎峰度夏、迎峰度冬和平峰等场景。

## 4. 评测数据

### 4.1 本版本业务数据

本版本使用<strong>客户侧用电量与调度负荷</strong>两类业务数据，均覆盖9个地区。客户侧日电量为日粒度，数据日期为2019年1月1日至2026年6月22日；调度负荷为96点负荷曲线，数据日期为2019年1月1日至2026年10月11日。

负荷曲线任务使用15分钟分辨率的调度负荷序列，日电量任务使用逐日客户侧用电量序列。模型分别预测各地区序列，主榜单不对不同业务维度或平行序列进行隐式混合。

### 4.2 评测集构造

评测集按照任务定义和切片规则，从上述业务数据中选取地区、历史区间、开展日、目标区间和配套气象数据。日电量任务按逐日序列组织历史输入和目标值，T+96按96点曲线组织历史输入和目标值。

对于每个开展日，切片同时包含模型输入和评分所需的真实值：<strong>历史输入截至开展日，预测目标从D+1日开始</strong>。D+7保留未来7个日点，D+40保留未来40个日点，T+96保留次日96个曲线点。开展日逐日滚动后，形成跨季节、跨年度样本。

### 4.3 实际评测窗口

T+96的评测窗口为2024年2月5日至2026年3月20日，D+7为2020年2月3日至2026年6月16日，D+40为2020年1月20日至2026年5月13日。各任务仅使用对应窗口所需的数据切片，源数据范围不等同于实际评测范围。

### 4.4 气象协变量

气象源数据包括温度、湿度、降雨和风速等实况观测。<strong>不同模型使用的协变量字段和处理方式存在差异，具体配置见各模型卡。</strong>

有协变量评测使用预测期同期气象实况，对应理想气象信息条件，其结果不等同于生产业务中使用实际气象预报可达到的精度。除预测期气象实况外，其余输入数据严格截至开展日；无协变量配置不向模型提供预测期气象数据。

### 4.5 数据版本与公开范围

评测数据依据切片规则从业务数据构造。每个基准版本对应确定的评测数据和评测协议，模型在同一版本下接受评测并形成可比较结果。

<strong>业务数据库可以持续更新，已发布基准版本的评测数据和协议保持不变。</strong>数据或协议发生实质变化时，通过新版本发布；新增模型通过新的评测轮次进入榜单。

原始业务数据、逐点明细和内部快照文件<strong>暂不公开</strong>，仅在受控环境保存。公开材料提供数据范围、任务构造和结果汇总，不提供原始业务数据下载。

## 5. 评测协议

评测协议<strong>统一模型作答和结果评价方式</strong>，使不同模型在同一任务与数据条件下获得可比较成绩。

### 5.1 分地区评测与输入输出

<strong>平台按地区分别组织评测。</strong>每个地区独立构造历史输入和预测目标，模型分别返回该地区的预测结果。主指标先计算“地区×开展日”样本指标，再对全部样本等权平均，不以各地区加总负荷或电量代替分地区评分；考虑区域规模权重的负荷／电量加权准确率作为辅助口径另行计算。

平台按任务提供截至开展日的历史负荷或电量序列，历史输入包含开展日当天。模型按自身上下文窗口截取输入，并按协议返回完整预测序列：T+96返回次日96个曲线点，D+7返回未来7个日点，D+40返回未来40个日点。返回点数不足或调用超时记为作答失败。

### 5.2 协变量与气象时间口径

有、无协变量配置分别记录模型版本。日电量树模型和时序基础模型使用最高、最低、平均气温，T+96协变量模型另使用湿度、降雨量和风速，Prophet-Cov另含节假日特征，具体字段见4.4节及模型卡。

有协变量评测使用预测期同期气象实况，对应<strong>理想气象信息条件</strong>；无协变量配置不向模型提供预测期气象数据。除预测期气象实况外，其余输入数据均截至开展日。

### 5.3 训练与评测窗口

<strong>年度训练段按开展年划分。</strong>对于分段训练的深度时序网络，开展日属于年份Y时，使用该年1月1日截止的权重，训练数据仅包含该日期之前的历史数据。

- <strong>日电量任务</strong>：2020年的开展日使用训练截止2020-01-01的权重，2021年的开展日使用训练截止2021-01-01的权重，依此类推至2026年。每份权重仅使用对应截止日前的数据训练，7个开展年共形成7个训练段。
- <strong>T+96任务</strong>：2024年的开展日使用训练截止2024-01-01的权重，2025年使用训练截止2025-01-01的权重，2026年使用训练截止2026-01-01的权重，共形成3个训练段。

模型实际训练窗口、上下文长度和网络参数记录在模型版本中。统计与机器学习模型按开展日拟合，不使用上述分段权重；任务分块、并发和资源分配属于运行配置。

### 5.4 指标与作答规则

主指标为准确率，辅助指标为MAE、RMSE及负荷／电量加权准确率。真实值为0或缺失的点不参与汇总，失败样本准确率按0分计入平均，排名使用未舍入成绩。完整公式见第8章。

## 6. 模型训练与推理方式

### 6.1 统计模型

<strong>统计模型按开展日重新估计参数。</strong>每次根据当时可获取的历史序列拟合模型，再生成预测期结果，不保存跨开展日统一使用的权重。

本版本的ARIMA使用固定阶数进行逐期拟合，Prophet在此基础上配置季节性、节假日及可选气象外生变量。具体参数见9.4节及模型卡。

### 6.2 机器学习模型

<strong>机器学习模型按开展日完成特征构造和训练。</strong>历史窗口先转换为训练样本，再由树模型拟合输入特征与目标值之间的关系，最后生成预测期结果。

本版本的XGBoost、LightGBM和GBDT共用逐期训练机制，树数量、深度及有／无气象协变量配置分别记录，具体实现见9.4节及模型卡。

### 6.3 深度时序网络

<strong>深度时序网络采用“分段训练、按开展日路由、冻结推理”的方式。</strong>模型先按训练段和地区离线训练，推理时选择对应开展日的权重，截取模型上下文并一次输出预测期结果，推理阶段不继续更新权重。

本版本的8种深度架构共用上述机制，训练段、输入长度、参数量和权重清单分别记录，具体模型见9.1节及模型卡。

### 6.4 时序基础模型

<strong>时序基础模型使用固定预训练权重进行零样本推理。</strong>模型加载公开权重后，根据输入上下文和协变量配置生成预测，不在本基准数据上继续训练。

本版本使用Chronos和TimesFM系列模型，官方权重仓库、revision和上下文配置见9.2节及模型卡。

### 6.5 比较边界

各模型采用统一的任务切分、输入约束和评分口径，但<strong>训练数据来源、模型规模和计算成本不同</strong>。公开预训练模型的预训练语料不由本基准控制，本基准仅约束其在本基准业务数据上的追加训练行为。

## 7. 评测流程

运行平台以业务场景为起点，将任务需求转化为基准版本和模型成绩，具体执行以下步骤：

1. <strong>明确业务场景与任务定义</strong>  
   根据日前调度、周前安排或月度计划，确定预测对象、开展方式、预测周期和样本单元。

2. <strong>构造评测数据并制定协议</strong>  
   按切片规则选取业务序列、历史区间和预测目标，形成评测集；同时配置输入输出、协变量、训练段、评测窗口和评分规则。

3. <strong>确定基准版本</strong>  
   固定评测数据和协议，记录数据快照及指纹，形成可供不同模型重复使用的基准版本。

4. <strong>滚动出题并执行模型</strong>  
   以“地区×开展日”为样本单元逐日滚动，按协议封装输入。统计与机器学习模型按开展日拟合，深度时序网络选择对应训练段权重，时序基础模型使用固定预训练权重推理。点数不符或调用超时记为作答失败。

5. <strong>逐点评分并聚合成绩</strong>  
   对照真实值计算单点准确率、绝对误差和平方误差，先形成样本指标，再按样本等权聚合，另行计算负荷／电量加权辅助口径。

6. <strong>归档模型版本与评测结果</strong>  
   将成绩与基准版本、模型版本、关键配置、工件清单和评测日期关联，按评测轮次形成固定榜单。

上述流程汇总如下：

```mermaid
flowchart TB
    A[业务场景与任务定义] --> B[构造评测数据]
    A --> C[制定评测协议]
    B --> D[形成基准版本]
    C --> D
    D --> E[滚动评测任务]
    F[模型版本与模型卡] --> G[模型训练或推理]
    C --> G
    E --> G
    G --> H[逐点评分与样本聚合]
    H --> I[固定榜单与评测轮次]
    I --> J[结果核验与版本归档]
```

## 8. 指标与排名规则

设样本为 $i$，样本内有效评价点为 $t$，有效点数为 $n_i$，全部样本数为 $N$，真实值为 $y_{it}$，预测值为 $\hat y_{it}$。

### 8.1 准确率

单点准确率：

$$
a_{it}=\max\left(0,1-\frac{|\hat y_{it}-y_{it}|}{|y_{it}|}\right)
$$

样本准确率与榜单准确率：

$$
A_i=\frac{1}{n_i}\sum_{t=1}^{n_i}a_{it},\qquad A=\frac{1}{N}\sum_{i=1}^{N}A_i
$$

榜单以百分比展示准确率，<strong>数值越高越好</strong>。

### 8.2 MAE

$$
MAE_i=\frac{1}{n_i}\sum_{t=1}^{n_i}|\hat y_{it}-y_{it}|,\qquad MAE=\frac{1}{N}\sum_{i=1}^{N}MAE_i
$$

MAE反映平均绝对误差量级，<strong>数值越小越好</strong>。

### 8.3 RMSE

$$
RMSE_i=\sqrt{\frac{1}{n_i}\sum_{t=1}^{n_i}(\hat y_{it}-y_{it})^2},\qquad RMSE=\frac{1}{N}\sum_{i=1}^{N}RMSE_i
$$

RMSE对较大误差赋予更高权重，<strong>数值越小越好</strong>。T+96的MAE、RMSE单位为MW，日电量任务单位为万kWh。

### 8.4 负荷／电量加权准确率

设区域 $r$ 在评测期内的平均真实负荷或电量为 $w_r$，区域准确率为 $A_r$。以 $w_r$ 为权重，对各区域准确率进行加权，得到负荷／电量加权准确率：

$$
A_w=\frac{\sum_r w_rA_r}{\sum_r w_r}
$$

主榜单准确率采用地区样本等权聚合，加权准确率作为辅助口径体现区域体量差异。

### 8.5 无效点、失败样本与排名

真实值为0或缺失的点不参与准确率、MAE和RMSE汇总。模型须返回任务要求的全部预测点，返回点数不符或调用超时记为作答失败，该样本准确率按0分计入平均。MAE和RMSE仅基于成功返回且有效的预测—真实值点对计算，不为失败样本构造0误差；因此，准确率公式中的 $N$ 包含失败样本，MAE和RMSE公式中的 $N$ 仅包括具有有效误差点的样本。排名使用未舍入的原始成绩。

## 9. 模型版本与实验配置

本次发布包含<strong>49个模型评测版本</strong>。公开预训练模型通过官方仓库和revision定位，内部训练模型通过代码快照、训练配置和权重清单定位，逐期拟合模型通过实现库、参数和拟合协议定位。

模型卡是具体模型评测版本的结构化档案。每个榜单条目通过评测版本标识关联模型卡，模型卡记录实现版本、参数量、协变量、训练配置、权重或拟合协议，以及对应榜单成绩。

### 9.1 参评模型与设置

| 模型类别 | 参评模型 | 设置方式 |
|---|---|---|
| 统计模型 | ARIMA、Prophet（有／无协变量） | 按开展日拟合 |
| 机器学习模型 | XGBoost（有／无协变量）、LightGBM（有／无协变量）、GBDT（有／无协变量） | 按开展日训练 |
| 深度时序网络 | LSTM、DLinear、TSMixer、TiDE、PatchTST、iTransformer、Autoformer、TimesNet | 分段训练，按开展日路由权重 |
| 时序基础模型 | Chronos-3-Large（有／无协变量）、Chronos-2（有／无协变量）、Chronos-Bolt、Chronos-T5、TimesFM-3.0（有／无协变量） | 固定预训练权重，按模型能力设置上下文配置 |

### 9.2 公开预训练权重

| 模型 | 官方仓库 | revision |
|---|---|---|
| Chronos-2 | https://huggingface.co/amazon/chronos-2 | `29ec3766d36d6f73f0696f85560a422f50e8498c` |
| Chronos-Bolt-Base | https://huggingface.co/amazon/chronos-bolt-base | `5d9f166d69f47aef3401367a7b842e78fe97b121` |
| Chronos-T5-Base | https://huggingface.co/amazon/chronos-t5-base | `ad294eaacead15db499b740ea4122266dd2a81a2` |
| Chronos-3-Large | https://huggingface.co/amazon/chronos-3-large | `7145d9f8c5e26d06b13dd03a26cb3276e22be9f6` |
| TimesFM-3.0-PyTorch | https://huggingface.co/google/timesfm-3.0-pytorch | `297aa8f81ab7e152fa70c00de64e2da596d50572` |

### 9.3 内部训练配置

本版本8种深度时序网络按实现来源分为两类：

- **7种基于TSLib的模型**：DLinear、TSMixer、TiDE、PatchTST、iTransformer、Autoformer和TimesNet，使用THUML的[Time-Series-Library](https://github.com/thuml/Time-Series-Library)模型实现。
- **1种自定义模型**：LSTM使用平台自定义的PyTorch基线实现，不使用TSLib模型实现。

平台另设统一的训练与推理适配代码，负责业务数据接入、分段训练、权重路由和统一调用。TSLib是模型实现库，不是参评模型本身。

上述8种模型采用标准化、Adam优化器和MSE损失，最多训练30轮，早停patience为4，学习率为0.001，随机种子为2026。

TSLib相关实现的上游版本为[thuml/Time-Series-Library@4e938a1767106324dd753b2a44832bf870a0252e](https://github.com/thuml/Time-Series-Library/commit/4e938a1767106324dd753b2a44832bf870a0252e)，该版本经368个上游文件的Git对象哈希比对确认。本次保存的训练与推理适配代码快照标识为<strong>PTSB-TSLIB-CODE-202612-v1</strong>，包含88个源码和脚本文件，快照整体SHA256为`36909ec9ec7ca0c41746db291c868211621e5a2a9e19aca652184e86c3fb935e`，用于判断后续评测是否仍使用同一份适配代码，避免代码变化影响结果复核。

### 9.4 逐期拟合实现版本

| 模型 | 实现库 | 版本 |
|---|---|---|
| ARIMA | [statsmodels](https://www.statsmodels.org/stable/index.html) | 0.14.6 |
| Prophet | [prophet](https://facebook.github.io/prophet/) | 1.5.0 |
| XGBoost | [xgboost](https://xgboost.readthedocs.io/) | 3.0.5 |
| LightGBM | [lightgbm](https://lightgbm.readthedocs.io/) | 3.3.5 |
| GBDT | [scikit-learn](https://scikit-learn.org/stable/) | 1.7.2 |

完整逐模型配置见[附录A](#附录a模型版本汇总)及[模型版本索引](../model_cards/index.zh-CN.md)。

## 10. 评测结果

### 10.1 结果概览

<strong>时序基础模型在三类任务中均位居本次榜单前列</strong>。T+96、D+7、D+40榜首均为Chronos-3-Large-Cov，准确率分别为97.93%、96.59%、93.71%。

在本次配置下，Chronos-3-Large使用气象协变量后，准确率较无协变量版本在T+96、D+7和D+40分别提高0.05、1.11和1.76个百分点。Chronos-2使用气象协变量后，准确率较无协变量版本分别提高0.25、0.66和1.80个百分点；TimesFM使用气象协变量后，准确率较无协变量版本分别提高0.20、0.88和1.26个百分点。协变量的影响随模型和任务变化，不构成对所有模型的一致提升结论。

统计、机器学习和深度时序网络在不同任务上的表现存在差异。完整比较同时参考准确率、MAE、RMSE和加权辅助口径，不以单一指标推断全部预测能力。

### 10.2 完整榜单

#### 日前负荷曲线预测（T+96）榜单


| 排名 | 模型 | 参数量 | 协变量 | 模型类别 | 准确率 | MAE / RMSE（MW） | 负荷加权 | 评测时间 |
|:---:|:---|:---:|---|---|---:|---:|:---|:---:|
| 1 | [Chronos-3-Large-Cov](../model_cards/PTSB-Chronos-3-Large-Cov-T96-v1.zh-CN.md) | 1.5B | 气象实况 | 时序基础模型 | 97.93% | 73.38 / 127.27 | 98.08% | 2026-12-10 |
| 2 | [Chronos-3-Large](../model_cards/PTSB-Chronos-3-Large-T96-v1.zh-CN.md) | 1.5B | 无 | 时序基础模型 | 97.88% | 75.80 / 132.17 | 98.02% | 2026-12-10 |
| 3 | [Chronos-2-Cov](../model_cards/PTSB-Chronos-2-Cov-T96-v1.zh-CN.md) | 120M | 气象实况 | 时序基础模型 | 97.42% | 95.43 / 163.55 | 97.53% | 2026-12-10 |
| 4 | [TimesFM-3.0-Cov](../model_cards/PTSB-TimesFM-3.0-Cov-T96-v1.zh-CN.md) | 330M | 气象实况 | 时序基础模型 | 97.41% | 96.70 / 167.14 | 97.50% | 2026-12-12 |
| 5 | [TimesFM-3.0](../model_cards/PTSB-TimesFM-3.0-T96-v1.zh-CN.md) | 330M | 无 | 时序基础模型 | 97.21% | 106.22 / 187.65 | 97.31% | 2026-12-11 |
| 6 | [Chronos-2](../model_cards/PTSB-Chronos-2-T96-v1.zh-CN.md) | 120M | 无 | 时序基础模型 | 97.17% | 108.25 / 187.04 | 97.24% | 2026-12-11 |
| 7 | [PTSB-iTransformer-T96-v1](../model_cards/PTSB-iTransformer-T96-v1.zh-CN.md) | 116K | 无 | 深度时序网络 | 97.08% | 110.11 / 179.99 | 97.21% | 2026-12-11 |
| 8 | [PTSB-TimesNet-T96-v1](../model_cards/PTSB-TimesNet-T96-v1.zh-CN.md) | 9.8M | 无 | 深度时序网络 | 97.04% | 111.42 / 182.75 | 97.15% | 2026-12-10 |
| 9 | [Chronos-Bolt](../model_cards/PTSB-Chronos-Bolt-T96-v1.zh-CN.md) | 205M | 无 | 时序基础模型 | 97.03% | 113.25 / 197.86 | 97.11% | 2026-12-10 |
| 10 | [PTSB-TSMixer-T96-v1](../model_cards/PTSB-TSMixer-T96-v1.zh-CN.md) | 238K | 无 | 深度时序网络 | 97.03% | 114.15 / 187.02 | 97.13% | 2026-12-10 |
| 11 | [PTSB-TiDE-T96-v1](../model_cards/PTSB-TiDE-T96-v1.zh-CN.md) | 382K | 无 | 深度时序网络 | 96.97% | 116.88 / 197.89 | 97.05% | 2026-12-11 |
| 12 | [PTSB-DLinear-T96-v1](../model_cards/PTSB-DLinear-T96-v1.zh-CN.md) | 129K | 无 | 深度时序网络 | 96.94% | 117.03 / 198.25 | 96.99% | 2026-12-10 |
| 13 | [PTSB-PatchTST-T96-v1](../model_cards/PTSB-PatchTST-T96-v1.zh-CN.md) | 904K | 无 | 深度时序网络 | 96.94% | 115.88 / 187.29 | 97.05% | 2026-12-11 |
| 14 | [PTSB-GBDT-Cov-T96-v1](../model_cards/PTSB-GBDT-Cov-T96-v1.zh-CN.md) | — | 气象实况 | 机器学习 | 96.88% | 116.29 / 190.39 | 96.95% | 2026-12-11 |
| 15 | [PTSB-LightGBM-Cov-T96-v1](../model_cards/PTSB-LightGBM-Cov-T96-v1.zh-CN.md) | — | 气象实况 | 机器学习 | 96.84% | 117.47 / 193.17 | 96.92% | 2026-12-11 |
| 16 | [Chronos-T5](../model_cards/PTSB-Chronos-T5-T96-v1.zh-CN.md) | 200M | 无 | 时序基础模型 | 96.80% | 124.82 / 214.68 | 96.86% | 2026-12-11 |
| 17 | [PTSB-XGBoost-Cov-T96-v1](../model_cards/PTSB-XGBoost-Cov-T96-v1.zh-CN.md) | — | 气象实况 | 机器学习 | 96.77% | 120.30 / 199.33 | 96.85% | 2026-12-11 |
| 18 | [PTSB-GBDT-T96-v1](../model_cards/PTSB-GBDT-T96-v1.zh-CN.md) | — | 无 | 机器学习 | 96.53% | 132.31 / 220.84 | 96.59% | 2026-12-11 |
| 19 | [PTSB-LightGBM-T96-v1](../model_cards/PTSB-LightGBM-T96-v1.zh-CN.md) | — | 无 | 机器学习 | 96.44% | 135.46 / 226.40 | 96.50% | 2026-12-10 |
| 20 | [PTSB-XGBoost-T96-v1](../model_cards/PTSB-XGBoost-T96-v1.zh-CN.md) | — | 无 | 机器学习 | 96.26% | 143.11 / 239.93 | 96.31% | 2026-12-10 |
| 21 | [PTSB-LSTM-T96-v1](../model_cards/PTSB-LSTM-T96-v1.zh-CN.md) | 57K | 无 | 深度时序网络 | 95.90% | 163.14 / 256.59 | 95.85% | 2026-12-10 |
| 22 | [PTSB-ARIMA-DAY-v1](../model_cards/PTSB-ARIMA-DAY-v1.zh-CN.md) | — | 无 | 统计模型 | 95.68% | 167.26 / 271.63 | 95.63% | 2026-12-11 |
| 23 | [PTSB-Autoformer-T96-v1](../model_cards/PTSB-Autoformer-T96-v1.zh-CN.md) | 757K | 无 | 深度时序网络 | 93.25% | 259.01 / 393.81 | 93.28% | 2026-12-11 |
| 24 | [PTSB-Prophet-T96-v1](../model_cards/PTSB-Prophet-T96-v1.zh-CN.md) | — | 无 | 统计模型 | 89.94% | 376.16 / 552.14 | 89.86% | 2026-12-11 |
| 25 | [PTSB-Prophet-Cov-T96-v1](../model_cards/PTSB-Prophet-Cov-T96-v1.zh-CN.md) | — | 气象实况+节假日 | 统计模型 | 89.60% | 393.51 / 577.23 | 89.45% | 2026-12-11 |

#### 周前日电量预测（D+7）榜单


| 排名 | 模型 | 参数量 | 协变量 | 模型类别 | 准确率 | MAE / RMSE（万kWh） | 电量加权 | 评测时间 |
|:---:|:---|:---:|---|---|---:|---:|:---|:---:|
| 1 | [Chronos-3-Large-Cov](../model_cards/PTSB-Chronos-3-Large-Cov-DAY-v1.zh-CN.md) | 1.5B | 气象实况 | 时序基础模型 | 96.59% | 247.20 / 434.54 | 96.70% | 2026-12-09 |
| 2 | [TimesFM-3.0-Cov](../model_cards/PTSB-TimesFM-3.0-Cov-DAY-v1.zh-CN.md) | 330M | 气象实况 | 时序基础模型 | 96.25% | 277.21 / 477.60 | 96.30% | 2026-12-08 |
| 3 | [Chronos-2-Cov](../model_cards/PTSB-Chronos-2-Cov-DAY-v1.zh-CN.md) | 120M | 气象实况 | 时序基础模型 | 95.98% | 305.12 / 507.19 | 96.00% | 2026-12-08 |
| 4 | [Chronos-3-Large](../model_cards/PTSB-Chronos-3-Large-DAY-v1.zh-CN.md) | 1.5B | 无 | 时序基础模型 | 95.48% | 354.35 / 604.20 | 95.50% | 2026-12-09 |
| 5 | [TimesFM-3.0](../model_cards/PTSB-TimesFM-3.0-DAY-v1.zh-CN.md) | 330M | 无 | 时序基础模型 | 95.37% | 364.30 / 621.55 | 95.34% | 2026-12-04 |
| 6 | [Chronos-2](../model_cards/PTSB-Chronos-2-DAY-v1.zh-CN.md) | 120M | 无 | 时序基础模型 | 95.32% | 368.18 / 624.63 | 95.32% | 2026-12-04 |
| 7 | [Chronos-T5](../model_cards/PTSB-Chronos-T5-DAY-v1.zh-CN.md) | 200M | 无 | 时序基础模型 | 95.01% | 394.86 / 665.04 | 94.95% | 2026-12-04 |
| 8 | [Chronos-Bolt](../model_cards/PTSB-Chronos-Bolt-DAY-v1.zh-CN.md) | 205M | 无 | 时序基础模型 | 94.92% | 401.75 / 669.02 | 94.83% | 2026-12-04 |
| 9 | [PTSB-ARIMA-DAY-v1](../model_cards/PTSB-ARIMA-DAY-v1.zh-CN.md) | — | 无 | 统计模型 | 94.81% | 410.60 / 692.61 | 94.66% | 2026-12-09 |
| 10 | [PTSB-Prophet-Cov-DAY-v1](../model_cards/PTSB-Prophet-Cov-DAY-v1.zh-CN.md) | — | 气象实况+节假日 | 统计模型 | 93.51% | 508.39 / 809.35 | 93.39% | 2026-12-08 |
| 11 | [PTSB-Prophet-DAY-v1](../model_cards/PTSB-Prophet-DAY-v1.zh-CN.md) | — | 无 | 统计模型 | 93.11% | 551.04 / 882.38 | 92.95% | 2026-12-03 |
| 12 | [PTSB-LightGBM-Cov-DAY-v1](../model_cards/PTSB-LightGBM-Cov-DAY-v1.zh-CN.md) | — | 气象实况 | 机器学习 | 91.49% | 678.08 / 1160.59 | 90.87% | 2026-12-08 |
| 13 | [PTSB-GBDT-Cov-DAY-v1](../model_cards/PTSB-GBDT-Cov-DAY-v1.zh-CN.md) | — | 气象实况 | 机器学习 | 91.36% | 692.38 / 1201.59 | 90.72% | 2026-12-08 |
| 14 | [PTSB-PatchTST-DAY-v1](../model_cards/PTSB-PatchTST-DAY-v1.zh-CN.md) | 419K | 无 | 深度时序网络 | 91.34% | 655.77 / 1010.18 | 91.14% | 2026-12-05 |
| 15 | [PTSB-TiDE-DAY-v1](../model_cards/PTSB-TiDE-DAY-v1.zh-CN.md) | 78K | 无 | 深度时序网络 | 91.17% | 679.94 / 1074.08 | 90.81% | 2026-12-05 |
| 16 | [PTSB-XGBoost-Cov-DAY-v1](../model_cards/PTSB-XGBoost-Cov-DAY-v1.zh-CN.md) | — | 气象实况 | 机器学习 | 91.13% | 716.09 / 1248.16 | 90.44% | 2026-12-08 |
| 17 | [PTSB-iTransformer-DAY-v1](../model_cards/PTSB-iTransformer-DAY-v1.zh-CN.md) | 76K | 无 | 深度时序网络 | 90.98% | 694.77 / 1057.22 | 90.64% | 2026-12-05 |
| 18 | [PTSB-LightGBM-DAY-v1](../model_cards/PTSB-LightGBM-DAY-v1.zh-CN.md) | — | 无 | 机器学习 | 90.23% | 806.46 / 1357.07 | 89.34% | 2026-12-04 |
| 19 | [PTSB-GBDT-DAY-v1](../model_cards/PTSB-GBDT-DAY-v1.zh-CN.md) | — | 无 | 机器学习 | 90.05% | 818.97 / 1383.54 | 89.18% | 2026-12-03 |
| 20 | [PTSB-DLinear-DAY-v1](../model_cards/PTSB-DLinear-DAY-v1.zh-CN.md) | 7.8K | 无 | 深度时序网络 | 90.03% | 814.17 / 1207.04 | 89.58% | 2026-12-05 |
| 21 | [PTSB-XGBoost-DAY-v1](../model_cards/PTSB-XGBoost-DAY-v1.zh-CN.md) | — | 无 | 机器学习 | 89.95% | 827.56 / 1401.72 | 89.07% | 2026-12-04 |
| 22 | [PTSB-TimesNet-DAY-v1](../model_cards/PTSB-TimesNet-DAY-v1.zh-CN.md) | 9.7M | 无 | 深度时序网络 | 89.19% | 855.49 / 1362.03 | 88.20% | 2026-12-05 |
| 23 | [PTSB-Autoformer-DAY-v1](../model_cards/PTSB-Autoformer-DAY-v1.zh-CN.md) | 757K | 无 | 深度时序网络 | 88.41% | 922.82 / 1436.26 | 87.31% | 2026-12-05 |
| 24 | [PTSB-TSMixer-DAY-v1](../model_cards/PTSB-TSMixer-DAY-v1.zh-CN.md) | 29K | 无 | 深度时序网络 | 86.37% | 1170.90 / 1777.69 | 85.45% | 2026-12-05 |
| 25 | [PTSB-LSTM-DAY-v1](../model_cards/PTSB-LSTM-DAY-v1.zh-CN.md) | 53K | 无 | 深度时序网络 | 78.54% | 1999.85 / 2852.87 | 76.54% | 2026-12-05 |

#### 月度日电量预测（D+40）榜单


| 排名 | 模型 | 参数量 | 协变量 | 模型类别 | 准确率 | MAE / RMSE（万kWh） | 电量加权 | 评测时间 |
|:---:|:---|:---:|---|---|---:|---:|:---|:---:|
| 1 | [Chronos-3-Large-Cov](../model_cards/PTSB-Chronos-3-Large-Cov-DAY-v1.zh-CN.md) | 1.5B | 气象实况 | 时序基础模型 | 93.71% | 451.45 / 844.83 | 93.59% | 2026-12-09 |
| 2 | [TimesFM-3.0-Cov](../model_cards/PTSB-TimesFM-3.0-Cov-DAY-v1.zh-CN.md) | 330M | 气象实况 | 时序基础模型 | 93.08% | 502.11 / 891.72 | 92.91% | 2026-12-08 |
| 3 | [Chronos-2-Cov](../model_cards/PTSB-Chronos-2-Cov-DAY-v1.zh-CN.md) | 120M | 气象实况 | 时序基础模型 | 92.77% | 529.75 / 922.43 | 92.60% | 2026-12-08 |
| 4 | [Chronos-3-Large](../model_cards/PTSB-Chronos-3-Large-DAY-v1.zh-CN.md) | 1.5B | 无 | 时序基础模型 | 91.95% | 610.87 / 1037.32 | 91.78% | 2026-12-09 |
| 5 | [TimesFM-3.0](../model_cards/PTSB-TimesFM-3.0-DAY-v1.zh-CN.md) | 330M | 无 | 时序基础模型 | 91.82% | 634.89 / 1061.41 | 91.50% | 2026-12-04 |
| 6 | [Chronos-2](../model_cards/PTSB-Chronos-2-DAY-v1.zh-CN.md) | 120M | 无 | 时序基础模型 | 90.97% | 706.60 / 1206.61 | 90.56% | 2026-12-04 |
| 7 | [Chronos-T5](../model_cards/PTSB-Chronos-T5-DAY-v1.zh-CN.md) | 200M | 无 | 时序基础模型 | 90.49% | 747.17 / 1234.63 | 90.06% | 2026-12-04 |
| 8 | [PTSB-ARIMA-DAY-v1](../model_cards/PTSB-ARIMA-DAY-v1.zh-CN.md) | — | 无 | 统计模型 | 90.47% | 744.11 / 1259.36 | 89.99% | 2026-12-04 |
| 9 | [Chronos-Bolt](../model_cards/PTSB-Chronos-Bolt-DAY-v1.zh-CN.md) | 205M | 无 | 时序基础模型 | 90.34% | 752.54 / 1243.87 | 89.96% | 2026-12-04 |
| 10 | [PTSB-LightGBM-Cov-DAY-v1](../model_cards/PTSB-LightGBM-Cov-DAY-v1.zh-CN.md) | — | 气象实况 | 机器学习 | 90.16% | 791.17 / 1293.95 | 89.46% | 2026-12-08 |
| 11 | [PTSB-GBDT-Cov-DAY-v1](../model_cards/PTSB-GBDT-Cov-DAY-v1.zh-CN.md) | — | 气象实况 | 机器学习 | 90.15% | 795.07 / 1314.30 | 89.45% | 2026-12-08 |
| 12 | [PTSB-XGBoost-Cov-DAY-v1](../model_cards/PTSB-XGBoost-Cov-DAY-v1.zh-CN.md) | — | 气象实况 | 机器学习 | 90.02% | 812.29 / 1349.99 | 89.24% | 2026-12-08 |
| 13 | [PTSB-Prophet-Cov-DAY-v1](../model_cards/PTSB-Prophet-Cov-DAY-v1.zh-CN.md) | — | 气象实况+节假日 | 统计模型 | 89.64% | 810.81 / 1373.53 | 89.35% | 2026-12-08 |
| 14 | [PTSB-Prophet-DAY-v1](../model_cards/PTSB-Prophet-DAY-v1.zh-CN.md) | — | 无 | 统计模型 | 88.96% | 875.03 / 1458.20 | 88.62% | 2026-12-03 |
| 15 | [PTSB-LightGBM-DAY-v1](../model_cards/PTSB-LightGBM-DAY-v1.zh-CN.md) | — | 无 | 机器学习 | 88.72% | 939.69 / 1520.33 | 87.69% | 2026-12-04 |
| 16 | [PTSB-TiDE-DAY-v1](../model_cards/PTSB-TiDE-DAY-v1.zh-CN.md) | 78K | 无 | 深度时序网络 | 88.62% | 891.29 / 1417.46 | 87.90% | 2026-12-05 |
| 17 | [PTSB-GBDT-DAY-v1](../model_cards/PTSB-GBDT-DAY-v1.zh-CN.md) | — | 无 | 机器学习 | 88.60% | 949.75 / 1534.32 | 87.59% | 2026-12-04 |
| 18 | [PTSB-XGBoost-DAY-v1](../model_cards/PTSB-XGBoost-DAY-v1.zh-CN.md) | — | 无 | 机器学习 | 88.52% | 956.51 / 1554.07 | 87.50% | 2026-12-04 |
| 19 | [PTSB-PatchTST-DAY-v1](../model_cards/PTSB-PatchTST-DAY-v1.zh-CN.md) | 419K | 无 | 深度时序网络 | 88.28% | 921.82 / 1483.23 | 87.46% | 2026-12-05 |
| 20 | [PTSB-iTransformer-DAY-v1](../model_cards/PTSB-iTransformer-DAY-v1.zh-CN.md) | 76K | 无 | 深度时序网络 | 87.86% | 969.06 / 1524.33 | 86.90% | 2026-12-05 |
| 21 | [PTSB-TimesNet-DAY-v1](../model_cards/PTSB-TimesNet-DAY-v1.zh-CN.md) | 9.7M | 无 | 深度时序网络 | 87.06% | 1034.84 / 1610.70 | 85.85% | 2026-12-05 |
| 22 | [PTSB-Autoformer-DAY-v1](../model_cards/PTSB-Autoformer-DAY-v1.zh-CN.md) | 757K | 无 | 深度时序网络 | 86.52% | 1103.41 / 1692.91 | 85.14% | 2026-12-05 |
| 23 | [PTSB-DLinear-DAY-v1](../model_cards/PTSB-DLinear-DAY-v1.zh-CN.md) | 7.8K | 无 | 深度时序网络 | 85.53% | 1274.85 / 1903.36 | 84.38% | 2026-12-05 |
| 24 | [PTSB-TSMixer-DAY-v1](../model_cards/PTSB-TSMixer-DAY-v1.zh-CN.md) | 29K | 无 | 深度时序网络 | 83.00% | 1501.06 / 2239.36 | 81.78% | 2026-12-05 |
| 25 | [PTSB-LSTM-DAY-v1](../model_cards/PTSB-LSTM-DAY-v1.zh-CN.md) | 53K | 无 | 深度时序网络 | 78.74% | 1978.93 / 2823.29 | 76.82% | 2026-12-05 |



## 11. 局限性

1. 原始业务数据、内部训练权重、逐点预测明细和调用日志暂不公开，公开材料用于说明基准设计、模型版本和固定结果，完整重算和外部复现需要授权访问相应数据与工件。

2. 本版本聚焦9个地区的负荷与电量预测，结果向其他地区和电力任务扩展时需要重新验证。
3. 有协变量评测使用预测期气象实况，属于理想气象信息条件，不能直接代表生产业务中使用真实气象预报的精度。
4. 公开预训练模型的预训练语料不由本基准控制，不能对其全部历史训练数据作绝对追溯。
5. 各类模型的训练数据、参数量和计算成本不同，榜单不构成严格控制变量实验。
6. 本次结果反映固定模型版本和实验配置，超参数、训练段或数据覆盖变化可能改变成绩。
7. 逐日滚动窗口高度重叠，样本数和评价点数用于描述评测规模，不代表同等数量的独立统计观测。
8. 本版本未提供置信区间或统计显著性检验，微小分差不应直接解释为统计显著差异。

## 附录A：模型版本汇总

| 评测版本 | 类别 | 参数量 | 任务 | 协变量 | 训练方式 | 关键配置 |
|---|---|---:|---|---|---|---|
| [PTSB-Chronos-2-Cov-T96-v1](../model_cards/PTSB-Chronos-2-Cov-T96-v1.zh-CN.md) | 时序基础模型 | 120M | T+96 | 气象实况 | 零样本推理 | 公开预训练权重·实际用8192点 |
| [PTSB-Chronos-2-T96-v1](../model_cards/PTSB-Chronos-2-T96-v1.zh-CN.md) | 时序基础模型 | 120M | T+96 | 无 | 零样本推理 | 公开预训练权重·实际用8192点 |
| [PTSB-Chronos-3-Large-Cov-T96-v1](../model_cards/PTSB-Chronos-3-Large-Cov-T96-v1.zh-CN.md) | 时序基础模型 | 1.5B | T+96 | 气象实况 | 零样本推理 | 公开预训练权重·实际用32768点 |
| [PTSB-Chronos-3-Large-T96-v1](../model_cards/PTSB-Chronos-3-Large-T96-v1.zh-CN.md) | 时序基础模型 | 1.5B | T+96 | 无 | 零样本推理 | 公开预训练权重·实际用32768点 |
| [PTSB-Chronos-Bolt-T96-v1](../model_cards/PTSB-Chronos-Bolt-T96-v1.zh-CN.md) | 时序基础模型 | 205M | T+96 | 无 | 零样本推理 | 公开预训练权重·实际用2048点 |
| [PTSB-Chronos-T5-T96-v1](../model_cards/PTSB-Chronos-T5-T96-v1.zh-CN.md) | 时序基础模型 | 200M | T+96 | 无 | 零样本推理 | 公开预训练权重·实际用512点 |
| [PTSB-TimesFM-3.0-Cov-T96-v1](../model_cards/PTSB-TimesFM-3.0-Cov-T96-v1.zh-CN.md) | 时序基础模型 | 330M | T+96 | 气象实况 | 零样本推理 | 公开预训练权重·实际用2048点 |
| [PTSB-TimesFM-3.0-T96-v1](../model_cards/PTSB-TimesFM-3.0-T96-v1.zh-CN.md) | 时序基础模型 | 330M | T+96 | 无 | 零样本推理 | 公开预训练权重·实际用2048点 |
| [PTSB-GBDT-Cov-T96-v1](../model_cards/PTSB-GBDT-Cov-T96-v1.zh-CN.md) | 机器学习 | — | T+96 | 气象实况 | 逐期现场拟合 | 200树·深5·全量历史输入（365天×96点） |
| [PTSB-GBDT-T96-v1](../model_cards/PTSB-GBDT-T96-v1.zh-CN.md) | 机器学习 | — | T+96 | 无 | 逐期现场拟合 | 200树·深5·全量历史输入（365天×96点） |
| [PTSB-LightGBM-Cov-T96-v1](../model_cards/PTSB-LightGBM-Cov-T96-v1.zh-CN.md) | 机器学习 | — | T+96 | 气象实况 | 逐期现场拟合 | 300树·深8·全量历史输入（365天×96点） |
| [PTSB-LightGBM-T96-v1](../model_cards/PTSB-LightGBM-T96-v1.zh-CN.md) | 机器学习 | — | T+96 | 无 | 逐期现场拟合 | 300树·深8·全量历史输入（365天×96点） |
| [PTSB-XGBoost-Cov-T96-v1](../model_cards/PTSB-XGBoost-Cov-T96-v1.zh-CN.md) | 机器学习 | — | T+96 | 气象实况 | 逐期现场拟合 | 300树·深8·全量历史输入（365天×96点） |
| [PTSB-XGBoost-T96-v1](../model_cards/PTSB-XGBoost-T96-v1.zh-CN.md) | 机器学习 | — | T+96 | 无 | 逐期现场拟合 | 300树·深8·全量历史输入（365天×96点） |
| [PTSB-Autoformer-T96-v1](../model_cards/PTSB-Autoformer-T96-v1.zh-CN.md) | 深度时序网络 | 757K | T+96 | 无 | 分段滚动训练 | 轻量配置·实际用336点 |
| [PTSB-DLinear-T96-v1](../model_cards/PTSB-DLinear-T96-v1.zh-CN.md) | 深度时序网络 | 129K | T+96 | 无 | 分段滚动训练 | 轻量配置·实际用672点 |
| [PTSB-LSTM-T96-v1](../model_cards/PTSB-LSTM-T96-v1.zh-CN.md) | 深度时序网络 | 57K | T+96 | 无 | 分段滚动训练 | 轻量配置·分段输入336/672点 |
| [PTSB-PatchTST-T96-v1](../model_cards/PTSB-PatchTST-T96-v1.zh-CN.md) | 深度时序网络 | 904K | T+96 | 无 | 分段滚动训练 | 轻量配置·实际用672点 |
| [PTSB-TSMixer-T96-v1](../model_cards/PTSB-TSMixer-T96-v1.zh-CN.md) | 深度时序网络 | 238K | T+96 | 无 | 分段滚动训练 | 轻量配置·实际用672点 |
| [PTSB-TiDE-T96-v1](../model_cards/PTSB-TiDE-T96-v1.zh-CN.md) | 深度时序网络 | 382K | T+96 | 无 | 分段滚动训练 | 轻量配置·实际用672点 |
| [PTSB-TimesNet-T96-v1](../model_cards/PTSB-TimesNet-T96-v1.zh-CN.md) | 深度时序网络 | 9.8M | T+96 | 无 | 分段滚动训练 | 轻量配置·实际用336点 |
| [PTSB-iTransformer-T96-v1](../model_cards/PTSB-iTransformer-T96-v1.zh-CN.md) | 深度时序网络 | 116K | T+96 | 无 | 分段滚动训练 | 轻量配置·实际用672点 |
| [PTSB-Prophet-Cov-T96-v1](../model_cards/PTSB-Prophet-Cov-T96-v1.zh-CN.md) | 统计模型 | — | T+96 | 气象实况+节假日 | 逐期现场拟合 | 节假日+气象外生变量·全量历史输入（365天×96点） |
| [PTSB-Prophet-T96-v1](../model_cards/PTSB-Prophet-T96-v1.zh-CN.md) | 统计模型 | — | T+96 | 无 | 逐期现场拟合 | 年/周/日季节性·全量历史输入（365天×96点） |
| [PTSB-Chronos-2-Cov-DAY-v1](../model_cards/PTSB-Chronos-2-Cov-DAY-v1.zh-CN.md) | 时序基础模型 | 120M | D+7、D+40 | 气象实况 | 零样本推理 | 公开预训练权重·输入365天逐日值 |
| [PTSB-Chronos-2-DAY-v1](../model_cards/PTSB-Chronos-2-DAY-v1.zh-CN.md) | 时序基础模型 | 120M | D+7、D+40 | 无 | 零样本推理 | 公开预训练权重·输入365天逐日值 |
| [PTSB-Chronos-3-Large-Cov-DAY-v1](../model_cards/PTSB-Chronos-3-Large-Cov-DAY-v1.zh-CN.md) | 时序基础模型 | 1.5B | D+7、D+40 | 气象实况 | 零样本推理 | 公开预训练权重·输入365天逐日值 |
| [PTSB-Chronos-3-Large-DAY-v1](../model_cards/PTSB-Chronos-3-Large-DAY-v1.zh-CN.md) | 时序基础模型 | 1.5B | D+7、D+40 | 无 | 零样本推理 | 公开预训练权重·输入365天逐日值 |
| [PTSB-Chronos-Bolt-DAY-v1](../model_cards/PTSB-Chronos-Bolt-DAY-v1.zh-CN.md) | 时序基础模型 | 205M | D+7、D+40 | 无 | 零样本推理 | 公开预训练权重·输入365天逐日值 |
| [PTSB-Chronos-T5-DAY-v1](../model_cards/PTSB-Chronos-T5-DAY-v1.zh-CN.md) | 时序基础模型 | 200M | D+7、D+40 | 无 | 零样本推理 | 公开预训练权重·输入365天逐日值 |
| [PTSB-TimesFM-3.0-Cov-DAY-v1](../model_cards/PTSB-TimesFM-3.0-Cov-DAY-v1.zh-CN.md) | 时序基础模型 | 330M | D+7、D+40 | 气象实况 | 零样本推理 | 公开预训练权重·输入365天逐日值 |
| [PTSB-TimesFM-3.0-DAY-v1](../model_cards/PTSB-TimesFM-3.0-DAY-v1.zh-CN.md) | 时序基础模型 | 330M | D+7、D+40 | 无 | 零样本推理 | 公开预训练权重·输入365天逐日值 |
| [PTSB-GBDT-Cov-DAY-v1](../model_cards/PTSB-GBDT-Cov-DAY-v1.zh-CN.md) | 机器学习 | — | D+7、D+40 | 气象实况 | 逐期现场拟合 | 200树·深5·全量历史输入 |
| [PTSB-GBDT-DAY-v1](../model_cards/PTSB-GBDT-DAY-v1.zh-CN.md) | 机器学习 | — | D+7、D+40 | 无 | 逐期现场拟合 | 200树·深5·全量历史输入 |
| [PTSB-LightGBM-Cov-DAY-v1](../model_cards/PTSB-LightGBM-Cov-DAY-v1.zh-CN.md) | 机器学习 | — | D+7、D+40 | 气象实况 | 逐期现场拟合 | 300树·深8·全量历史输入 |
| [PTSB-LightGBM-DAY-v1](../model_cards/PTSB-LightGBM-DAY-v1.zh-CN.md) | 机器学习 | — | D+7、D+40 | 无 | 逐期现场拟合 | 300树·深8·全量历史输入 |
| [PTSB-XGBoost-Cov-DAY-v1](../model_cards/PTSB-XGBoost-Cov-DAY-v1.zh-CN.md) | 机器学习 | — | D+7、D+40 | 气象实况 | 逐期现场拟合 | 300树·深8·全量历史输入 |
| [PTSB-XGBoost-DAY-v1](../model_cards/PTSB-XGBoost-DAY-v1.zh-CN.md) | 机器学习 | — | D+7、D+40 | 无 | 逐期现场拟合 | 300树·深8·全量历史输入 |
| [PTSB-Autoformer-DAY-v1](../model_cards/PTSB-Autoformer-DAY-v1.zh-CN.md) | 深度时序网络 | 757K | D+7、D+40 | 无 | 分段滚动训练 | 轻量配置·实际用96点 |
| [PTSB-DLinear-DAY-v1](../model_cards/PTSB-DLinear-DAY-v1.zh-CN.md) | 深度时序网络 | 7.8K | D+7、D+40 | 无 | 分段滚动训练 | 轻量配置·实际用96点 |
| [PTSB-LSTM-DAY-v1](../model_cards/PTSB-LSTM-DAY-v1.zh-CN.md) | 深度时序网络 | 53K | D+7、D+40 | 无 | 分段滚动训练 | 轻量配置·实际用96点 |
| [PTSB-PatchTST-DAY-v1](../model_cards/PTSB-PatchTST-DAY-v1.zh-CN.md) | 深度时序网络 | 419K | D+7、D+40 | 无 | 分段滚动训练 | 轻量配置·实际用96点 |
| [PTSB-TSMixer-DAY-v1](../model_cards/PTSB-TSMixer-DAY-v1.zh-CN.md) | 深度时序网络 | 29K | D+7、D+40 | 无 | 分段滚动训练 | 轻量配置·实际用96点 |
| [PTSB-TiDE-DAY-v1](../model_cards/PTSB-TiDE-DAY-v1.zh-CN.md) | 深度时序网络 | 78K | D+7、D+40 | 无 | 分段滚动训练 | 轻量配置·实际用96点 |
| [PTSB-TimesNet-DAY-v1](../model_cards/PTSB-TimesNet-DAY-v1.zh-CN.md) | 深度时序网络 | 9.7M | D+7、D+40 | 无 | 分段滚动训练 | 轻量配置·实际用96点 |
| [PTSB-iTransformer-DAY-v1](../model_cards/PTSB-iTransformer-DAY-v1.zh-CN.md) | 深度时序网络 | 76K | D+7、D+40 | 无 | 分段滚动训练 | 轻量配置·实际用96点 |
| [PTSB-ARIMA-DAY-v1](../model_cards/PTSB-ARIMA-DAY-v1.zh-CN.md) | 统计模型 | — | D+7、D+40、T+96 | 无 | 逐期现场拟合 | 固定阶数(2,1,2)·全量历史输入 |
| [PTSB-Prophet-Cov-DAY-v1](../model_cards/PTSB-Prophet-Cov-DAY-v1.zh-CN.md) | 统计模型 | — | D+7、D+40 | 气象实况+节假日 | 逐期现场拟合 | 节假日+气象外生变量·全量历史输入 |
| [PTSB-Prophet-DAY-v1](../model_cards/PTSB-Prophet-DAY-v1.zh-CN.md) | 统计模型 | — | D+7、D+40 | 无 | 逐期现场拟合 | 年/周/日季节性·全量历史输入 |

## 附录B：内部权重清单摘要

公开清单仅收录9个榜单参评地区的权重工件。日电量模型每份清单63个工件，T+96模型每份清单27个工件，16份清单共720个参评工件。T+96训练阶段另外形成的24个非参评工件受控保存，不纳入公开参评清单，也不计入榜单样本数。原始评测记录核对显示，8个T+96内部训练模型均为6975次调用、9个评分地区，地区统计中不存在汇总序列。

| 评测版本 | 训练段 | 权重文件 | 已核验 | 清单 |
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

## 附录C：评测调用样例

以下以日前负荷曲线（T+96）为例，展示一次评测调用的字段结构和评分过程。示例数值仅用于演示，不代表真实样本或实际评测结果。字段结构与当前评测服务接口一致。

<strong>第一步：系统出题</strong>。评测系统向模型服务发送标准化请求信封，示例如下。

```jsonc
// 请求：评测系统 → 模型服务（POST /predict）
{
  "taskId": "eval_run_66900",          // 评测运行标识
  "taskType": "01",                    // 任务类型码（日前=01）
  "modelId": "TSLIB_LSTM_96_V1",       // 模型调用标识
  "scenario": "01",                    // 场景码（96点负荷曲线）
  "resultUrl": "",                     // 结果回调地址（同步评测时为空）
  "sceneTags": [],                     // 场景标签（供文本引导类模型使用，当前评测为空）
  "inputData": [{
    "jobFlag": "DEMO_20260301_REGION_B",  // 样本标识（区域编码_开展日_地区，原样带回）
    "orgNo": "ORG_DEMO",                  // 区域编码
    "predictPeriod": "01",
    "startFcTime": "202603020000",     // 预测区间起点：开展日次日 00:00
    "endFcTime":   "202603022345",     // 预测区间终点：当日 23:45
    "columeNames": ["time", "load", "temperature", "humidity"],
                                       // 列声明：时间、负荷、气温、湿度
    "data": [
      ["202503020000", "1023.5", "8.2", "61"],
      ["202503020015", "1017.8", "8.1", "62"],
      // …… 历史行：截至开展日 365 天 × 96 点，含同期气象实况 ……
      ["202603012345", "1210.6", "9.1", "58"],
      ["202603020000", "",       "9.3", "57"],
      ["202603020015", "",       "9.2", "58"]
      // …… 预测期行：负荷留空，附同期气象实况 ……
    ]
  }]
}
```

<strong>第二步：模型作答</strong>。模型服务逐样本返回预测结果，示例如下。

```jsonc
// 响应：模型服务 → 评测系统
{
  "code": 200,
  "message": "success",
  "data": {
    "code": 200,
    "result": [{
      "sampleId": "DEMO_20260301_REGION_B",   // 与请求一致
      "jobFlag":  "DEMO_20260301_REGION_B",
      "orgNo": "ORG_DEMO",
      "data": [
        { "time": "202603020000", "value": 1052.4 },
        { "time": "202603020015", "value": 1044.9 }
        // …… 共 96 个预测点 ……
      ]
    }]
  }
}
```

<strong>第三步：逐点评分</strong>。评测系统对照真实值逐点打分，结果如下。

| 时间 | 预测值（MW） | 真实值（MW） | 单点准确率 |
|:---|---:|---:|---:|
| 00:00 | 1052.4 | 1048.2 | 99.60% |
| 00:15 | 1044.9 | 1053.6 | 99.17% |
| …… | …… | …… | …… |
| <strong>本样本（96 点平均）</strong> | | | <strong>97.42%</strong> |


## 附录D：版本与完整性

基准版本为v1.0.0。榜单按评测轮次归档，本次归档轮次为2026年12月，固定结果位于`results/2026-12/`。后续评测使用独立轮次目录，不覆盖历史结果。模型版本、配置和工件清单位于`model_cards/`、`configs/`和`manifests/`。

公开材料中的全部文件记录于`SHA256SUMS`。运行以下命令校验模型卡、配置、榜单、工件清单、相对链接和文件指纹：

```bash
python tools/validate_release.py
```
