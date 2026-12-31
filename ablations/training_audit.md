# 四组消融的源域迭代审计

已核对 **52 / 52** 个任务。各组使用同一任务的基线 v1，按四次尝试的先后顺序保留通过验收的版本。拒绝后沿用上次保留版本。

| 来源 | 任务 | 尝试 | 接受 | 拒绝 | 已返回调用 | Token | 缺 Token 日志 | 缺原始回复 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 本次迭代 | 31 | 124 | 119 | 5 | 234 | 3,778,990 | 0 | 0 |
| 已有记录 | 21 | 84 | 78 | 6 | 148 | 2,228,337 | 0 | 0 |
| 合计 | 52 | 208 | 197 | 11 | 382 | 6,007,327 | 0 | 0 |

已有记录来自前三组各 7 个旧任务。本次迭代包含这三组各 6 个新增任务和移除抗过拟合的 13 个任务。历史配置连续拒绝上限为 3，本次为 4，只汇总实际完成四次尝试的任务。

按运行批次和候选版本匹配 tokens.csv 中的已返回调用，含微修和重试。只统计归档有据的调用，不能据此核算服务商账单。逐次明细、脚本和回复哈希见[审计数据](training_audit.json)。

核对冻结数据文件及映射后指纹、各版本两套聚合的输入和规则数。从开发集投票逐行重算多数票、混淆矩阵和类别均衡 Q，只有增量严格大于 0.01 才验收。按源码核对每轮最多 5 项改动和候选来源。

移除抗过拟合时，核对训练集命中拦截为零、折间波动惩罚为零、每个候选和整组的优化分数均等于 Q 或其增量。已核对 52 轮，52 轮记录到非零训练冲突率。按基线命中门槛回算有 10 个候选符合拦截条件，实际拦截 0 个。

| 实验 | 源任务 | 来源 | 保留版 | 接受 | 调用 | Token |
|---|---|---|---|---:|---:|---:|
| no_residual | [IMDb](../no_residual/IMDb/report.md) | 已有记录 | v5 | 3 | 9 | 122,272 |
| no_residual | [AGnews](../no_residual/AGnews/report.md) | 已有记录 | v5 | 4 | 10 | 113,028 |
| no_residual | [Yelp](../no_residual/Yelp/report.md) | 已有记录 | v5 | 4 | 10 | 133,519 |
| no_residual | [EDOS](../no_residual/EDOS/report.md) | 已有记录 | v4 | 3 | 8 | 106,891 |
| no_residual | [SMS](../no_residual/SMS/report.md) | 已有记录 | v4 | 3 | 4 | 60,889 |
| no_residual | [YouTube](../no_residual/YouTube/report.md) | 已有记录 | v5 | 4 | 6 | 62,572 |
| no_residual | [Youtube_Collusion_Scam](../no_residual/Youtube_Collusion_Scam/report.md) | 已有记录 | v5 | 4 | 8 | 105,277 |
| no_residual | [tripadvisor](../no_residual/tripadvisor/report.md) | 本次迭代 | v4 | 3 | 9 | 180,084 |
| no_residual | [job_scams](../no_residual/job_scams/report.md) | 本次迭代 | v5 | 4 | 9 | 96,901 |
| no_residual | [sentube_en](../no_residual/sentube_en/report.md) | 本次迭代 | v5 | 3 | 7 | 69,363 |
| no_residual | [huffpost_4](../no_residual/huffpost_4/report.md) | 本次迭代 | v5 | 4 | 8 | 117,447 |
| no_residual | [rotten_tomatoes](../no_residual/rotten_tomatoes/report.md) | 本次迭代 | v5 | 4 | 9 | 168,705 |
| no_residual | [cmsb_en](../no_residual/cmsb_en/report.md) | 本次迭代 | v5 | 4 | 9 | 142,144 |
| joint_agent | [IMDb](../joint_agent/IMDb/report.md) | 已有记录 | v5 | 4 | 6 | 128,726 |
| joint_agent | [AGnews](../joint_agent/AGnews/report.md) | 已有记录 | v5 | 4 | 7 | 152,641 |
| joint_agent | [Yelp](../joint_agent/Yelp/report.md) | 已有记录 | v4 | 3 | 5 | 128,638 |
| joint_agent | [EDOS](../joint_agent/EDOS/report.md) | 已有记录 | v5 | 4 | 4 | 91,718 |
| joint_agent | [SMS](../joint_agent/SMS/report.md) | 已有记录 | v5 | 4 | 4 | 66,974 |
| joint_agent | [YouTube](../joint_agent/YouTube/report.md) | 已有记录 | v5 | 4 | 4 | 59,579 |
| joint_agent | [Youtube_Collusion_Scam](../joint_agent/Youtube_Collusion_Scam/report.md) | 已有记录 | v5 | 4 | 5 | 140,817 |
| joint_agent | [tripadvisor](../joint_agent/tripadvisor/report.md) | 本次迭代 | v5 | 4 | 5 | 120,189 |
| joint_agent | [job_scams](../joint_agent/job_scams/report.md) | 本次迭代 | v5 | 3 | 5 | 107,973 |
| joint_agent | [sentube_en](../joint_agent/sentube_en/report.md) | 本次迭代 | v5 | 4 | 4 | 64,433 |
| joint_agent | [huffpost_4](../joint_agent/huffpost_4/report.md) | 本次迭代 | v5 | 4 | 5 | 134,202 |
| joint_agent | [rotten_tomatoes](../joint_agent/rotten_tomatoes/report.md) | 本次迭代 | v5 | 4 | 4 | 130,430 |
| joint_agent | [cmsb_en](../joint_agent/cmsb_en/report.md) | 本次迭代 | v5 | 4 | 5 | 109,873 |
| no_set_level_selection | [IMDb](../no_set_level_selection/IMDb/report.md) | 已有记录 | v5 | 4 | 10 | 141,379 |
| no_set_level_selection | [AGnews](../no_set_level_selection/AGnews/report.md) | 已有记录 | v5 | 4 | 10 | 124,836 |
| no_set_level_selection | [Yelp](../no_set_level_selection/Yelp/report.md) | 已有记录 | v5 | 3 | 10 | 158,507 |
| no_set_level_selection | [EDOS](../no_set_level_selection/EDOS/report.md) | 已有记录 | v5 | 4 | 9 | 122,725 |
| no_set_level_selection | [SMS](../no_set_level_selection/SMS/report.md) | 已有记录 | v5 | 4 | 6 | 54,110 |
| no_set_level_selection | [YouTube](../no_set_level_selection/YouTube/report.md) | 已有记录 | v5 | 3 | 5 | 49,171 |
| no_set_level_selection | [Youtube_Collusion_Scam](../no_set_level_selection/Youtube_Collusion_Scam/report.md) | 已有记录 | v5 | 4 | 8 | 104,068 |
| no_set_level_selection | [tripadvisor](../no_set_level_selection/tripadvisor/report.md) | 本次迭代 | v5 | 4 | 9 | 183,069 |
| no_set_level_selection | [job_scams](../no_set_level_selection/job_scams/report.md) | 本次迭代 | v5 | 4 | 9 | 114,867 |
| no_set_level_selection | [sentube_en](../no_set_level_selection/sentube_en/report.md) | 本次迭代 | v5 | 4 | 6 | 65,633 |
| no_set_level_selection | [huffpost_4](../no_set_level_selection/huffpost_4/report.md) | 本次迭代 | v5 | 4 | 8 | 134,759 |
| no_set_level_selection | [rotten_tomatoes](../no_set_level_selection/rotten_tomatoes/report.md) | 本次迭代 | v5 | 4 | 9 | 194,823 |
| no_set_level_selection | [cmsb_en](../no_set_level_selection/cmsb_en/report.md) | 本次迭代 | v5 | 4 | 8 | 93,398 |
| no_overfit_guard | [IMDb](../no_overfit_guard/IMDb/report.md) | 本次迭代 | v5 | 4 | 9 | 147,287 |
| no_overfit_guard | [AGnews](../no_overfit_guard/AGnews/report.md) | 本次迭代 | v5 | 4 | 8 | 112,754 |
| no_overfit_guard | [Yelp](../no_overfit_guard/Yelp/report.md) | 本次迭代 | v5 | 4 | 8 | 163,278 |
| no_overfit_guard | [EDOS](../no_overfit_guard/EDOS/report.md) | 本次迭代 | v5 | 3 | 9 | 118,837 |
| no_overfit_guard | [SMS](../no_overfit_guard/SMS/report.md) | 本次迭代 | v5 | 4 | 8 | 74,364 |
| no_overfit_guard | [YouTube](../no_overfit_guard/YouTube/report.md) | 本次迭代 | v5 | 4 | 4 | 50,002 |
| no_overfit_guard | [Youtube_Collusion_Scam](../no_overfit_guard/Youtube_Collusion_Scam/report.md) | 本次迭代 | v5 | 4 | 8 | 131,946 |
| no_overfit_guard | [tripadvisor](../no_overfit_guard/tripadvisor/report.md) | 本次迭代 | v5 | 4 | 9 | 141,539 |
| no_overfit_guard | [job_scams](../no_overfit_guard/job_scams/report.md) | 本次迭代 | v5 | 3 | 10 | 101,454 |
| no_overfit_guard | [sentube_en](../no_overfit_guard/sentube_en/report.md) | 本次迭代 | v5 | 4 | 8 | 107,747 |
| no_overfit_guard | [huffpost_4](../no_overfit_guard/huffpost_4/report.md) | 本次迭代 | v5 | 4 | 8 | 119,169 |
| no_overfit_guard | [rotten_tomatoes](../no_overfit_guard/rotten_tomatoes/report.md) | 本次迭代 | v5 | 4 | 9 | 175,366 |
| no_overfit_guard | [cmsb_en](../no_overfit_guard/cmsb_en/report.md) | 本次迭代 | v5 | 4 | 8 | 106,954 |

## 运行中记录的异常

- [no_overfit_guard/job_scams/versions/v5/results](../no_overfit_guard/job_scams/versions/v5/results/errors.json) 的 MicroRepair 记录了 JSONDecodeError。微修响应未采用，按原流程使用此前已编译的候选。本轮 ΔQ 为 +0.019868，验收结果为接受。
