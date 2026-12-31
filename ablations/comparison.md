# ResCo-LF 四轮消融与双向迁移

13 个源任务组成 7 组双向实验。各源任务在自己的开发集上依次验收四轮，每轮至多保留 5 项编辑。YouTube 向两个目标迁移时共用一份保留脚本。14 个方向等权，数值均由目标测试集逐条预测复算。

表中 Δ 为消融减完整方法，单位为百分点。胜、平、负按未四舍五入的 Macro-F1 与完整方法配对计算。全量弱标 F1 将弃权计入漏判。覆盖率指有最终标签的比例，已覆盖准确率只计有输出的样本。

多数票直接迁移不需要目标标签。Snorkel 用目标验证集估计类别先验。下游 LR 在目标无标签训练集的非弃权样本上学习，按目标验证集从 C ∈ {0.1, 1, 10} 选参。LR 主表取五组都能训练的共同方向，训练缺类记为 —，预测单类保留实际分数。

[实验设置](README.md) · [源任务验收与用量](training_audit.md) · [逐方向数据](scores.csv) · [配对差值](comparison.json)

两项事后诊断分别分析了 [YouTube → SMS 的两条新增规则](youtube_sms.md)和 [CMSB → EDOS 对残差消融均值的影响](cmsb_edos.md)。

## 源任务结果

13 个源测试集等权，YouTube 只计算一次。LF 数为保留脚本中的平均规则条数。下方迁移主表按目标方向等权，另列按源任务等权的敏感性分析。

| 实验 | LF 数 | 多数票弱标 F1 | Snorkel 弱标 F1 |
|---|---:|---:|---:|
| 完整方法 | 21.23 | 62.92% | 60.20% |
| [移除残差引导](../no_residual/domain_summary.md) | 18.46 | 63.35% | 60.07% |
| [移除集合级选择](../no_set_level_selection/domain_summary.md) | 21.38 | 61.84% | 59.95% |
| [合并智能体](../joint_agent/domain_summary.md) | 21.00 | 64.90% | 63.16% |
| [移除抗过拟合机制](../no_overfit_guard/domain_summary.md) | 22.23 | 64.63% | 63.00% |

## 多数票

| 实验 | 覆盖率 | 已覆盖准确率 | 弱标 F1 | Δ | 胜 / 平 / 负 | LR F1（13 方向） | Δ | 胜 / 平 / 负 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [完整方法](full_transfer/report.md) | 30.21% | 76.34% | 31.37% | — | — | 66.49% | — | — |
| [移除残差引导](../no_residual/transfer/report.md) | 36.12% | 77.17% | 34.56% | +3.19 | 6 / 0 / 8 | 61.68% | -4.81 | 4 / 0 / 9 |
| [移除集合级选择](../no_set_level_selection/transfer/report.md) | 30.95% | 79.06% | 31.19% | -0.18 | 6 / 0 / 8 | 59.09% | -7.40 | 3 / 1 / 9 |
| [合并智能体](../joint_agent/transfer/report.md) | 34.84% | 73.08% | 32.38% | +1.01 | 7 / 0 / 7 | 59.81% | -6.68 | 3 / 1 / 9 |
| [移除抗过拟合机制](../no_overfit_guard/transfer/report.md) | 40.01% | 79.62% | 40.61% | +9.24 | 13 / 0 / 1 | 66.93% | +0.44 | 6 / 1 / 6 |

- 完整方法在 EDOS_to_CMSB、YCS_to_JobScams、JobScams_to_YCS 的 LR 仅预测一个类别。
- 移除残差引导在 YCS_to_JobScams 因训练弱标签缺类，无法训练 LR。
- 移除残差引导在 SMS_to_YouTube、JobScams_to_YCS 的 LR 仅预测一个类别。
- 移除集合级选择在 EDOS_to_CMSB、YCS_to_JobScams 的 LR 仅预测一个类别。
- 合并智能体在 YCS_to_JobScams 因训练弱标签缺类，无法训练 LR。
- 合并智能体在 IMDb_to_RottenTomatoes、JobScams_to_YCS 的 LR 仅预测一个类别。
- 合并智能体有 13 个方向产生弱标签，已覆盖准确率按这些方向平均。
- 移除抗过拟合机制在 EDOS_to_CMSB、YCS_to_JobScams、JobScams_to_YCS 的 LR 仅预测一个类别。

### 按源任务等权复核

先对同一源任务的目标取平均，再给各源相同权重。这样 YouTube 的脚本只计一份权重。最后一项逐次去掉一个源任务，展示剩余来源的弱标平均差值范围。跨过零表示差值方向对任务选择敏感。

| 实验 | 弱标 F1 | Δ | LR F1 | Δ | 去掉任一源后弱标 Δ 范围 |
|---|---:|---:|---:|---:|---:|
| 完整方法 | 31.63% | — | 65.70% | — | — |
| 移除残差引导 | 34.84% | +3.21 | 60.22% | -5.48 | -0.11 至 +4.11 |
| 移除集合级选择 | 31.51% | -0.12 | 58.07% | -7.63 | -1.01 至 +0.94 |
| 合并智能体 | 32.50% | +0.87 | 58.90% | -6.80 | -0.36 至 +1.77 |
| 移除抗过拟合机制 | 39.30% | +7.67 | 65.46% | -0.24 | +5.84 至 +8.63 |

### 直接弱标 Macro-F1

| 方向 | 完整方法 | 移除残差引导 | 移除集合级选择 | 合并智能体 | 移除抗过拟合机制 |
|---|---:|---:|---:|---:|---:|
| SMS → YouTube | [19.39%](full_transfer/forward/SMS_to_YouTube/report.md) | [16.13%](../no_residual/transfer/forward/SMS_to_YouTube/report.md) | [**28.26%**](../no_set_level_selection/transfer/forward/SMS_to_YouTube/report.md) | [9.47%](../joint_agent/transfer/forward/SMS_to_YouTube/report.md) | [27.24%](../no_overfit_guard/transfer/forward/SMS_to_YouTube/report.md) |
| YouTube → SMS | [20.09%](full_transfer/reverse/YouTube_to_SMS/report.md) | [24.49%](../no_residual/transfer/reverse/YouTube_to_SMS/report.md) | [20.46%](../no_set_level_selection/transfer/reverse/YouTube_to_SMS/report.md) | [25.35%](../joint_agent/transfer/reverse/YouTube_to_SMS/report.md) | [**69.60%**](../no_overfit_guard/transfer/reverse/YouTube_to_SMS/report.md) |
| YouTube → SenTube | [35.86%](full_transfer/forward/YouTube_to_SenTube/report.md) | [37.16%](../no_residual/transfer/forward/YouTube_to_SenTube/report.md) | [33.65%](../no_set_level_selection/transfer/forward/YouTube_to_SenTube/report.md) | [36.32%](../joint_agent/transfer/forward/YouTube_to_SenTube/report.md) | [**45.51%**](../no_overfit_guard/transfer/forward/YouTube_to_SenTube/report.md) |
| SenTube → YouTube | [40.33%](full_transfer/reverse/SenTube_to_YouTube/report.md) | [38.15%](../no_residual/transfer/reverse/SenTube_to_YouTube/report.md) | [27.50%](../no_set_level_selection/transfer/reverse/SenTube_to_YouTube/report.md) | [31.56%](../joint_agent/transfer/reverse/SenTube_to_YouTube/report.md) | [**48.16%**](../no_overfit_guard/transfer/reverse/SenTube_to_YouTube/report.md) |
| IMDb → RottenTomatoes | [5.97%](full_transfer/forward/IMDb_to_RottenTomatoes/report.md) | [5.92%](../no_residual/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [3.86%](../no_set_level_selection/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [3.14%](../joint_agent/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [**6.34%**](../no_overfit_guard/transfer/forward/IMDb_to_RottenTomatoes/report.md) |
| RottenTomatoes → IMDb | [71.53%](full_transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [70.01%](../no_residual/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [73.08%](../no_set_level_selection/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [74.53%](../joint_agent/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [**76.18%**](../no_overfit_guard/transfer/reverse/RottenTomatoes_to_IMDb/report.md) |
| Yelp → TripAdvisor | [67.35%](full_transfer/forward/Yelp_to_TripAdvisor/report.md) | [72.68%](../no_residual/transfer/forward/Yelp_to_TripAdvisor/report.md) | [66.59%](../no_set_level_selection/transfer/forward/Yelp_to_TripAdvisor/report.md) | [65.90%](../joint_agent/transfer/forward/Yelp_to_TripAdvisor/report.md) | [**80.81%**](../no_overfit_guard/transfer/forward/Yelp_to_TripAdvisor/report.md) |
| TripAdvisor → Yelp | [56.32%](full_transfer/reverse/TripAdvisor_to_Yelp/report.md) | [55.54%](../no_residual/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [55.59%](../no_set_level_selection/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [55.24%](../joint_agent/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [**61.94%**](../no_overfit_guard/transfer/reverse/TripAdvisor_to_Yelp/report.md) |
| AGNews → HuffPost | [34.89%](full_transfer/forward/AGNews_to_HuffPost/report.md) | [45.06%](../no_residual/transfer/forward/AGNews_to_HuffPost/report.md) | [32.61%](../no_set_level_selection/transfer/forward/AGNews_to_HuffPost/report.md) | [43.57%](../joint_agent/transfer/forward/AGNews_to_HuffPost/report.md) | [**46.20%**](../no_overfit_guard/transfer/forward/AGNews_to_HuffPost/report.md) |
| HuffPost → AGNews | [53.17%](full_transfer/reverse/HuffPost_to_AGNews/report.md) | [55.66%](../no_residual/transfer/reverse/HuffPost_to_AGNews/report.md) | [48.89%](../no_set_level_selection/transfer/reverse/HuffPost_to_AGNews/report.md) | [**61.77%**](../joint_agent/transfer/reverse/HuffPost_to_AGNews/report.md) | [59.15%](../no_overfit_guard/transfer/reverse/HuffPost_to_AGNews/report.md) |
| EDOS → CMSB | [18.38%](full_transfer/forward/EDOS_to_CMSB/report.md) | [10.84%](../no_residual/transfer/forward/EDOS_to_CMSB/report.md) | [28.89%](../no_set_level_selection/transfer/forward/EDOS_to_CMSB/report.md) | [**33.99%**](../joint_agent/transfer/forward/EDOS_to_CMSB/report.md) | [24.25%](../no_overfit_guard/transfer/forward/EDOS_to_CMSB/report.md) |
| CMSB → EDOS | [8.03%](full_transfer/reverse/CMSB_to_EDOS/report.md) | [**51.14%**](../no_residual/transfer/reverse/CMSB_to_EDOS/report.md) | [8.84%](../no_set_level_selection/transfer/reverse/CMSB_to_EDOS/report.md) | [12.02%](../joint_agent/transfer/reverse/CMSB_to_EDOS/report.md) | [8.27%](../no_overfit_guard/transfer/reverse/CMSB_to_EDOS/report.md) |
| YCS → JobScams | [**5.05%**](full_transfer/forward/YCS_to_JobScams/report.md) | [0.65%](../no_residual/transfer/forward/YCS_to_JobScams/report.md) | [4.33%](../no_set_level_selection/transfer/forward/YCS_to_JobScams/report.md) | [0.00%](../joint_agent/transfer/forward/YCS_to_JobScams/report.md) | [1.15%](../no_overfit_guard/transfer/forward/YCS_to_JobScams/report.md) |
| JobScams → YCS | [2.84%](full_transfer/reverse/JobScams_to_YCS/report.md) | [0.35%](../no_residual/transfer/reverse/JobScams_to_YCS/report.md) | [4.11%](../no_set_level_selection/transfer/reverse/JobScams_to_YCS/report.md) | [0.53%](../joint_agent/transfer/reverse/JobScams_to_YCS/report.md) | [**13.68%**](../no_overfit_guard/transfer/reverse/JobScams_to_YCS/report.md) |

### 目标域 TF-IDF + LR Macro-F1

| 方向 | 完整方法 | 移除残差引导 | 移除集合级选择 | 合并智能体 | 移除抗过拟合机制 |
|---|---:|---:|---:|---:|---:|
| SMS → YouTube | [39.08%](full_transfer/forward/SMS_to_YouTube/report.md) | [34.55%](../no_residual/transfer/forward/SMS_to_YouTube/report.md) | [42.48%](../no_set_level_selection/transfer/forward/SMS_to_YouTube/report.md) | [38.20%](../joint_agent/transfer/forward/SMS_to_YouTube/report.md) | [**47.25%**](../no_overfit_guard/transfer/forward/SMS_to_YouTube/report.md) |
| YouTube → SMS | [78.11%](full_transfer/reverse/YouTube_to_SMS/report.md) | [87.13%](../no_residual/transfer/reverse/YouTube_to_SMS/report.md) | [68.50%](../no_set_level_selection/transfer/reverse/YouTube_to_SMS/report.md) | [67.51%](../joint_agent/transfer/reverse/YouTube_to_SMS/report.md) | [**95.04%**](../no_overfit_guard/transfer/reverse/YouTube_to_SMS/report.md) |
| YouTube → SenTube | [73.89%](full_transfer/forward/YouTube_to_SenTube/report.md) | [71.16%](../no_residual/transfer/forward/YouTube_to_SenTube/report.md) | [74.09%](../no_set_level_selection/transfer/forward/YouTube_to_SenTube/report.md) | [74.08%](../joint_agent/transfer/forward/YouTube_to_SenTube/report.md) | [**74.10%**](../no_overfit_guard/transfer/forward/YouTube_to_SenTube/report.md) |
| SenTube → YouTube | [71.12%](full_transfer/reverse/SenTube_to_YouTube/report.md) | [43.30%](../no_residual/transfer/reverse/SenTube_to_YouTube/report.md) | [47.25%](../no_set_level_selection/transfer/reverse/SenTube_to_YouTube/report.md) | [44.11%](../joint_agent/transfer/reverse/SenTube_to_YouTube/report.md) | [**73.19%**](../no_overfit_guard/transfer/reverse/SenTube_to_YouTube/report.md) |
| IMDb → RottenTomatoes | [**59.42%**](full_transfer/forward/IMDb_to_RottenTomatoes/report.md) | [35.18%](../no_residual/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [41.73%](../no_set_level_selection/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [33.33%](../joint_agent/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [47.28%](../no_overfit_guard/transfer/forward/IMDb_to_RottenTomatoes/report.md) |
| RottenTomatoes → IMDb | [80.06%](full_transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [78.80%](../no_residual/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [75.93%](../no_set_level_selection/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [81.18%](../joint_agent/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [**83.57%**](../no_overfit_guard/transfer/reverse/RottenTomatoes_to_IMDb/report.md) |
| Yelp → TripAdvisor | [85.70%](full_transfer/forward/Yelp_to_TripAdvisor/report.md) | [71.56%](../no_residual/transfer/forward/Yelp_to_TripAdvisor/report.md) | [72.42%](../no_set_level_selection/transfer/forward/Yelp_to_TripAdvisor/report.md) | [73.97%](../joint_agent/transfer/forward/Yelp_to_TripAdvisor/report.md) | [**87.58%**](../no_overfit_guard/transfer/forward/Yelp_to_TripAdvisor/report.md) |
| TripAdvisor → Yelp | [**91.47%**](full_transfer/reverse/TripAdvisor_to_Yelp/report.md) | [89.91%](../no_residual/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [86.34%](../no_set_level_selection/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [89.68%](../joint_agent/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [88.22%](../no_overfit_guard/transfer/reverse/TripAdvisor_to_Yelp/report.md) |
| AGNews → HuffPost | [73.89%](full_transfer/forward/AGNews_to_HuffPost/report.md) | [**74.09%**](../no_residual/transfer/forward/AGNews_to_HuffPost/report.md) | [66.97%](../no_set_level_selection/transfer/forward/AGNews_to_HuffPost/report.md) | [73.40%](../joint_agent/transfer/forward/AGNews_to_HuffPost/report.md) | [70.96%](../no_overfit_guard/transfer/forward/AGNews_to_HuffPost/report.md) |
| HuffPost → AGNews | [**83.14%**](full_transfer/reverse/HuffPost_to_AGNews/report.md) | [81.54%](../no_residual/transfer/reverse/HuffPost_to_AGNews/report.md) | [81.07%](../no_set_level_selection/transfer/reverse/HuffPost_to_AGNews/report.md) | [81.58%](../joint_agent/transfer/reverse/HuffPost_to_AGNews/report.md) | [80.58%](../no_overfit_guard/transfer/reverse/HuffPost_to_AGNews/report.md) |
| EDOS → CMSB | [34.71%](full_transfer/forward/EDOS_to_CMSB/report.md) | [**42.51%**](../no_residual/transfer/forward/EDOS_to_CMSB/report.md) | [34.71%](../no_set_level_selection/transfer/forward/EDOS_to_CMSB/report.md) | [35.16%](../joint_agent/transfer/forward/EDOS_to_CMSB/report.md) | [34.71%](../no_overfit_guard/transfer/forward/EDOS_to_CMSB/report.md) |
| CMSB → EDOS | [58.09%](full_transfer/reverse/CMSB_to_EDOS/report.md) | [**61.34%**](../no_residual/transfer/reverse/CMSB_to_EDOS/report.md) | [37.22%](../no_set_level_selection/transfer/reverse/CMSB_to_EDOS/report.md) | [49.61%](../joint_agent/transfer/reverse/CMSB_to_EDOS/report.md) | [56.87%](../no_overfit_guard/transfer/reverse/CMSB_to_EDOS/report.md) |
| YCS → JobScams | [**48.93%**](full_transfer/forward/YCS_to_JobScams/report.md) | [—](../no_residual/transfer/forward/YCS_to_JobScams/report.md) | [**48.93%**](../no_set_level_selection/transfer/forward/YCS_to_JobScams/report.md) | [—](../joint_agent/transfer/forward/YCS_to_JobScams/report.md) | [**48.93%**](../no_overfit_guard/transfer/forward/YCS_to_JobScams/report.md) |
| JobScams → YCS | [35.71%](full_transfer/reverse/JobScams_to_YCS/report.md) | [30.77%](../no_residual/transfer/reverse/JobScams_to_YCS/report.md) | [**39.48%**](../no_set_level_selection/transfer/reverse/JobScams_to_YCS/report.md) | [35.71%](../joint_agent/transfer/reverse/JobScams_to_YCS/report.md) | [30.77%](../no_overfit_guard/transfer/reverse/JobScams_to_YCS/report.md) |

## Snorkel

| 实验 | 覆盖率 | 已覆盖准确率 | 弱标 F1 | Δ | 胜 / 平 / 负 | LR F1（12 方向） | Δ | 胜 / 平 / 负 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [完整方法](full_transfer/report.md) | 31.32% | 74.17% | 29.34% | — | — | 61.16% | — | — |
| [移除残差引导](../no_residual/transfer/report.md) | 37.02% | 76.32% | 33.51% | +4.17 | 8 / 0 / 6 | 59.35% | -1.81 | 5 / 1 / 6 |
| [移除集合级选择](../no_set_level_selection/transfer/report.md) | 31.86% | 77.50% | 29.73% | +0.39 | 6 / 0 / 8 | 57.18% | -3.98 | 3 / 2 / 7 |
| [合并智能体](../joint_agent/transfer/report.md) | 35.89% | 70.87% | 30.69% | +1.35 | 8 / 0 / 6 | 56.77% | -4.39 | 3 / 2 / 7 |
| [移除抗过拟合机制](../no_overfit_guard/transfer/report.md) | 41.33% | 78.28% | 38.08% | +8.74 | 13 / 0 / 1 | 63.68% | +2.52 | 8 / 0 / 4 |

- 完整方法在 YCS_to_JobScams 因训练弱标签缺类，无法训练 LR。
- 完整方法在 YouTube_to_SMS、CMSB_to_EDOS、JobScams_to_YCS 的 LR 仅预测一个类别。
- 移除残差引导在 YCS_to_JobScams 因训练弱标签缺类，无法训练 LR。
- 移除残差引导在 YouTube_to_SMS、JobScams_to_YCS 的 LR 仅预测一个类别。
- 移除集合级选择在 YCS_to_JobScams 因训练弱标签缺类，无法训练 LR。
- 移除集合级选择在 YouTube_to_SMS、YouTube_to_SenTube、CMSB_to_EDOS 的 LR 仅预测一个类别。
- 合并智能体在 YCS_to_JobScams、JobScams_to_YCS 因训练弱标签缺类，无法训练 LR。
- 合并智能体在 SMS_to_YouTube、YouTube_to_SMS、YouTube_to_SenTube、IMDb_to_RottenTomatoes、CMSB_to_EDOS 的 LR 仅预测一个类别。
- 合并智能体有 13 个方向产生弱标签，已覆盖准确率按这些方向平均。
- 移除抗过拟合机制在 YCS_to_JobScams 因训练弱标签缺类，无法训练 LR。
- 移除抗过拟合机制在 JobScams_to_YCS 的 LR 仅预测一个类别。

### 按源任务等权复核

先对同一源任务的目标取平均，再给各源相同权重。这样 YouTube 的脚本只计一份权重。最后一项逐次去掉一个源任务，展示剩余来源的弱标平均差值范围。跨过零表示差值方向对任务选择敏感。

| 实验 | 弱标 F1 | Δ | LR F1 | Δ | 去掉任一源后弱标 Δ 范围 |
|---|---:|---:|---:|---:|---:|
| 完整方法 | 30.15% | — | 62.23% | — | — |
| 移除残差引导 | 34.53% | +4.38 | 60.13% | -2.10 | +0.68 至 +5.52 |
| 移除集合级选择 | 30.65% | +0.51 | 58.02% | -4.21 | -0.36 至 +1.39 |
| 合并智能体 | 31.34% | +1.20 | 57.57% | -4.66 | +0.18 至 +2.48 |
| 移除抗过拟合机制 | 37.94% | +7.79 | 64.30% | +2.07 | +6.69 至 +8.83 |

### 直接弱标 Macro-F1

| 方向 | 完整方法 | 移除残差引导 | 移除集合级选择 | 合并智能体 | 移除抗过拟合机制 |
|---|---:|---:|---:|---:|---:|
| SMS → YouTube | [17.86%](full_transfer/forward/SMS_to_YouTube/report.md) | [21.41%](../no_residual/transfer/forward/SMS_to_YouTube/report.md) | [28.46%](../no_set_level_selection/transfer/forward/SMS_to_YouTube/report.md) | [3.70%](../joint_agent/transfer/forward/SMS_to_YouTube/report.md) | [**30.19%**](../no_overfit_guard/transfer/forward/SMS_to_YouTube/report.md) |
| YouTube → SMS | [9.59%](full_transfer/reverse/YouTube_to_SMS/report.md) | [11.47%](../no_residual/transfer/reverse/YouTube_to_SMS/report.md) | [9.96%](../no_set_level_selection/transfer/reverse/YouTube_to_SMS/report.md) | [13.59%](../joint_agent/transfer/reverse/YouTube_to_SMS/report.md) | [**40.78%**](../no_overfit_guard/transfer/reverse/YouTube_to_SMS/report.md) |
| YouTube → SenTube | [28.17%](full_transfer/forward/YouTube_to_SenTube/report.md) | [29.21%](../no_residual/transfer/forward/YouTube_to_SenTube/report.md) | [25.67%](../no_set_level_selection/transfer/forward/YouTube_to_SenTube/report.md) | [30.90%](../joint_agent/transfer/forward/YouTube_to_SenTube/report.md) | [**39.10%**](../no_overfit_guard/transfer/forward/YouTube_to_SenTube/report.md) |
| SenTube → YouTube | [38.86%](full_transfer/reverse/SenTube_to_YouTube/report.md) | [39.00%](../no_residual/transfer/reverse/SenTube_to_YouTube/report.md) | [28.79%](../no_set_level_selection/transfer/reverse/SenTube_to_YouTube/report.md) | [32.98%](../joint_agent/transfer/reverse/SenTube_to_YouTube/report.md) | [**47.35%**](../no_overfit_guard/transfer/reverse/SenTube_to_YouTube/report.md) |
| IMDb → RottenTomatoes | [5.97%](full_transfer/forward/IMDb_to_RottenTomatoes/report.md) | [5.92%](../no_residual/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [3.86%](../no_set_level_selection/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [3.14%](../joint_agent/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [**6.34%**](../no_overfit_guard/transfer/forward/IMDb_to_RottenTomatoes/report.md) |
| RottenTomatoes → IMDb | [75.66%](full_transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [72.05%](../no_residual/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [75.28%](../no_set_level_selection/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [76.78%](../joint_agent/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [**78.43%**](../no_overfit_guard/transfer/reverse/RottenTomatoes_to_IMDb/report.md) |
| Yelp → TripAdvisor | [58.46%](full_transfer/forward/Yelp_to_TripAdvisor/report.md) | [69.20%](../no_residual/transfer/forward/Yelp_to_TripAdvisor/report.md) | [65.44%](../no_set_level_selection/transfer/forward/Yelp_to_TripAdvisor/report.md) | [64.72%](../joint_agent/transfer/forward/Yelp_to_TripAdvisor/report.md) | [**78.82%**](../no_overfit_guard/transfer/forward/Yelp_to_TripAdvisor/report.md) |
| TripAdvisor → Yelp | [56.54%](full_transfer/reverse/TripAdvisor_to_Yelp/report.md) | [55.82%](../no_residual/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [55.63%](../no_set_level_selection/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [55.90%](../joint_agent/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [**61.69%**](../no_overfit_guard/transfer/reverse/TripAdvisor_to_Yelp/report.md) |
| AGNews → HuffPost | [35.22%](full_transfer/forward/AGNews_to_HuffPost/report.md) | [45.74%](../no_residual/transfer/forward/AGNews_to_HuffPost/report.md) | [32.92%](../no_set_level_selection/transfer/forward/AGNews_to_HuffPost/report.md) | [44.03%](../joint_agent/transfer/forward/AGNews_to_HuffPost/report.md) | [**47.04%**](../no_overfit_guard/transfer/forward/AGNews_to_HuffPost/report.md) |
| HuffPost → AGNews | [53.51%](full_transfer/reverse/HuffPost_to_AGNews/report.md) | [55.52%](../no_residual/transfer/reverse/HuffPost_to_AGNews/report.md) | [48.90%](../no_set_level_selection/transfer/reverse/HuffPost_to_AGNews/report.md) | [**61.51%**](../joint_agent/transfer/reverse/HuffPost_to_AGNews/report.md) | [58.66%](../no_overfit_guard/transfer/reverse/HuffPost_to_AGNews/report.md) |
| EDOS → CMSB | [20.10%](full_transfer/forward/EDOS_to_CMSB/report.md) | [10.81%](../no_residual/transfer/forward/EDOS_to_CMSB/report.md) | [31.03%](../no_set_level_selection/transfer/forward/EDOS_to_CMSB/report.md) | [**33.46%**](../joint_agent/transfer/forward/EDOS_to_CMSB/report.md) | [24.19%](../no_overfit_guard/transfer/forward/EDOS_to_CMSB/report.md) |
| CMSB → EDOS | [3.23%](full_transfer/reverse/CMSB_to_EDOS/report.md) | [**52.06%**](../no_residual/transfer/reverse/CMSB_to_EDOS/report.md) | [4.01%](../no_set_level_selection/transfer/reverse/CMSB_to_EDOS/report.md) | [8.23%](../joint_agent/transfer/reverse/CMSB_to_EDOS/report.md) | [5.73%](../no_overfit_guard/transfer/reverse/CMSB_to_EDOS/report.md) |
| YCS → JobScams | [**5.83%**](full_transfer/forward/YCS_to_JobScams/report.md) | [0.65%](../no_residual/transfer/forward/YCS_to_JobScams/report.md) | [2.97%](../no_set_level_selection/transfer/forward/YCS_to_JobScams/report.md) | [0.00%](../joint_agent/transfer/forward/YCS_to_JobScams/report.md) | [1.15%](../no_overfit_guard/transfer/forward/YCS_to_JobScams/report.md) |
| JobScams → YCS | [1.78%](full_transfer/reverse/JobScams_to_YCS/report.md) | [0.35%](../no_residual/transfer/reverse/JobScams_to_YCS/report.md) | [3.36%](../no_set_level_selection/transfer/reverse/JobScams_to_YCS/report.md) | [0.79%](../joint_agent/transfer/reverse/JobScams_to_YCS/report.md) | [**13.68%**](../no_overfit_guard/transfer/reverse/JobScams_to_YCS/report.md) |

### 目标域 TF-IDF + LR Macro-F1

| 方向 | 完整方法 | 移除残差引导 | 移除集合级选择 | 合并智能体 | 移除抗过拟合机制 |
|---|---:|---:|---:|---:|---:|
| SMS → YouTube | [40.97%](full_transfer/forward/SMS_to_YouTube/report.md) | [38.20%](../no_residual/transfer/forward/SMS_to_YouTube/report.md) | [42.48%](../no_set_level_selection/transfer/forward/SMS_to_YouTube/report.md) | [34.55%](../joint_agent/transfer/forward/SMS_to_YouTube/report.md) | [**46.48%**](../no_overfit_guard/transfer/forward/SMS_to_YouTube/report.md) |
| YouTube → SMS | [46.41%](full_transfer/reverse/YouTube_to_SMS/report.md) | [46.41%](../no_residual/transfer/reverse/YouTube_to_SMS/report.md) | [46.41%](../no_set_level_selection/transfer/reverse/YouTube_to_SMS/report.md) | [46.41%](../joint_agent/transfer/reverse/YouTube_to_SMS/report.md) | [**56.22%**](../no_overfit_guard/transfer/reverse/YouTube_to_SMS/report.md) |
| YouTube → SenTube | [52.34%](full_transfer/forward/YouTube_to_SenTube/report.md) | [55.05%](../no_residual/transfer/forward/YouTube_to_SenTube/report.md) | [49.46%](../no_set_level_selection/transfer/forward/YouTube_to_SenTube/report.md) | [49.46%](../joint_agent/transfer/forward/YouTube_to_SenTube/report.md) | [**57.50%**](../no_overfit_guard/transfer/forward/YouTube_to_SenTube/report.md) |
| SenTube → YouTube | [68.44%](full_transfer/reverse/SenTube_to_YouTube/report.md) | [44.91%](../no_residual/transfer/reverse/SenTube_to_YouTube/report.md) | [47.25%](../no_set_level_selection/transfer/reverse/SenTube_to_YouTube/report.md) | [44.11%](../joint_agent/transfer/reverse/SenTube_to_YouTube/report.md) | [**74.70%**](../no_overfit_guard/transfer/reverse/SenTube_to_YouTube/report.md) |
| IMDb → RottenTomatoes | [**59.08%**](full_transfer/forward/IMDb_to_RottenTomatoes/report.md) | [35.18%](../no_residual/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [42.02%](../no_set_level_selection/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [33.33%](../joint_agent/transfer/forward/IMDb_to_RottenTomatoes/report.md) | [47.28%](../no_overfit_guard/transfer/forward/IMDb_to_RottenTomatoes/report.md) |
| RottenTomatoes → IMDb | [84.50%](full_transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [79.74%](../no_residual/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [77.19%](../no_set_level_selection/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [83.47%](../joint_agent/transfer/reverse/RottenTomatoes_to_IMDb/report.md) | [**86.15%**](../no_overfit_guard/transfer/reverse/RottenTomatoes_to_IMDb/report.md) |
| Yelp → TripAdvisor | [56.15%](full_transfer/forward/Yelp_to_TripAdvisor/report.md) | [64.48%](../no_residual/transfer/forward/Yelp_to_TripAdvisor/report.md) | [67.69%](../no_set_level_selection/transfer/forward/Yelp_to_TripAdvisor/report.md) | [69.22%](../joint_agent/transfer/forward/Yelp_to_TripAdvisor/report.md) | [**80.40%**](../no_overfit_guard/transfer/forward/Yelp_to_TripAdvisor/report.md) |
| TripAdvisor → Yelp | [**91.77%**](full_transfer/reverse/TripAdvisor_to_Yelp/report.md) | [89.52%](../no_residual/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [86.01%](../no_set_level_selection/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [88.36%](../joint_agent/transfer/reverse/TripAdvisor_to_Yelp/report.md) | [87.05%](../no_overfit_guard/transfer/reverse/TripAdvisor_to_Yelp/report.md) |
| AGNews → HuffPost | [73.50%](full_transfer/forward/AGNews_to_HuffPost/report.md) | [**74.27%**](../no_residual/transfer/forward/AGNews_to_HuffPost/report.md) | [67.37%](../no_set_level_selection/transfer/forward/AGNews_to_HuffPost/report.md) | [73.60%](../joint_agent/transfer/forward/AGNews_to_HuffPost/report.md) | [70.33%](../no_overfit_guard/transfer/forward/AGNews_to_HuffPost/report.md) |
| HuffPost → AGNews | [**83.09%**](full_transfer/reverse/HuffPost_to_AGNews/report.md) | [81.25%](../no_residual/transfer/reverse/HuffPost_to_AGNews/report.md) | [80.62%](../no_set_level_selection/transfer/reverse/HuffPost_to_AGNews/report.md) | [80.41%](../joint_agent/transfer/reverse/HuffPost_to_AGNews/report.md) | [79.71%](../no_overfit_guard/transfer/reverse/HuffPost_to_AGNews/report.md) |
| EDOS → CMSB | [34.57%](full_transfer/forward/EDOS_to_CMSB/report.md) | [**41.55%**](../no_residual/transfer/forward/EDOS_to_CMSB/report.md) | [36.58%](../no_set_level_selection/transfer/forward/EDOS_to_CMSB/report.md) | [35.16%](../joint_agent/transfer/forward/EDOS_to_CMSB/report.md) | [35.08%](../no_overfit_guard/transfer/forward/EDOS_to_CMSB/report.md) |
| CMSB → EDOS | [43.10%](full_transfer/reverse/CMSB_to_EDOS/report.md) | [**61.60%**](../no_residual/transfer/reverse/CMSB_to_EDOS/report.md) | [43.10%](../no_set_level_selection/transfer/reverse/CMSB_to_EDOS/report.md) | [43.10%](../joint_agent/transfer/reverse/CMSB_to_EDOS/report.md) | [43.32%](../no_overfit_guard/transfer/reverse/CMSB_to_EDOS/report.md) |
| YCS → JobScams | [—](full_transfer/forward/YCS_to_JobScams/report.md) | [—](../no_residual/transfer/forward/YCS_to_JobScams/report.md) | [—](../no_set_level_selection/transfer/forward/YCS_to_JobScams/report.md) | [—](../joint_agent/transfer/forward/YCS_to_JobScams/report.md) | [—](../no_overfit_guard/transfer/forward/YCS_to_JobScams/report.md) |
| JobScams → YCS | [35.71%](full_transfer/reverse/JobScams_to_YCS/report.md) | [30.77%](../no_residual/transfer/reverse/JobScams_to_YCS/report.md) | [**36.10%**](../no_set_level_selection/transfer/reverse/JobScams_to_YCS/report.md) | [—](../joint_agent/transfer/reverse/JobScams_to_YCS/report.md) | [30.77%](../no_overfit_guard/transfer/reverse/JobScams_to_YCS/report.md) |

## 解读范围

每组每个源任务只有一条生成轨迹，两个方向可能共享语料，各组候选、保留规则数和实际 Token 用量也会变化。差值描述这批实验，不能单独证明统计显著性或跨域因果关系。
移除抗过拟合机制同时停用新增规则命中门槛、开发集分折波动惩罚和训练投票冲突惩罚，结果只能归于三项的整体变化。
