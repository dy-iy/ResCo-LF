# Job Scams → YCS 反向迁移

源域完成 4 轮尝试，使用[保留版 v5](versions/v1/lfs.py)。本域对照为 [Youtube_Collusion_Scam v7](../../../benchmark/Youtube_Collusion_Scam/versions/v7/lfs.py)。

各列依次给出迁移 / 本域测试结果，Δ 为迁移减本域，单位为百分点。覆盖率指聚合后给出标签的样本比例。弱标签和 TF-IDF + LR 均报告全量 Macro-F1，弃权计入真实类别的漏判。单类预测保留实际分数，跳过的训练记为 —。

| 聚合方式 | 覆盖率 | Δ | 弱标签 F1 | Δ | LR F1 | Δ | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/metrics.json) | 9.86% / 71.36% | -61.50 | 2.84% / 81.10% | -78.27 | 35.71% / 96.64% | -60.93 | LR 仅预测 no collusion scam |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 10.17% / 72.93% | -62.75 | 1.78% / 82.04% | -80.25 | 35.71% / 97.29% | -61.57 | LR 仅预测 no collusion scam |

## 非弃权样本数

| 聚合方式 | 训练集 | 测试集 | 本域弱标签 | 迁移 LR |
| --- | ---: | ---: | --- | --- |
| [simple_vote](versions/v1/simple_vote/weak_labels.csv) | 109 / 1,256 | 63 / 639 | [明细](../../../benchmark/Youtube_Collusion_Scam/versions/v7/simple_vote/metrics.json) | [明细](versions/v1/simple_vote/tfidf_lr_results/metrics.json) |
| [Snorkel](versions/v1/Snorkel/weak_labels.csv) | 112 / 1,256 | 65 / 639 | [明细](../../../benchmark/Youtube_Collusion_Scam/versions/v7/Snorkel/metrics.json) | [明细](versions/v1/Snorkel/tfidf_lr_results/metrics.json) |

## 各类样本数

| 聚合方式 | 类别 | 训练硬弱标签 | 测试弱标签 | 测试 LR 预测 |
| --- | --- | ---: | ---: | ---: |
| simple_vote | no collusion scam | 97 | 59 | 639 |
| simple_vote | collusion scam | 12 | 4 | 0 |
| Snorkel | no collusion scam | 110 | 64 | 639 |
| Snorkel | collusion scam | 2 | 1 | 0 |

## 规则触发情况

14 条规则中有 4 条在目标测试集投过票。下表按投票数列出前三条，准确率只统计该规则实际投票的样本。[全部规则](versions/v1/results/lf_quality.csv) · [逐行投票](versions/v1/results/lf_votes.csv)

| 规则 | 源验证准确率 | 目标测试投票数 | 目标测试覆盖率 | 目标测试准确率 |
| --- | ---: | ---: | ---: | ---: |
| `lf_non_scam_prof_pipeline_balance` | 96.46% | 61 | 9.55% | 9.84% |
| `lf_scam_home_income_balance` | 50.00% | 6 | 0.94% | 100.00% |
| `lf_spare_time_income` | 75.00% | 1 | 0.16% | 100.00% |
