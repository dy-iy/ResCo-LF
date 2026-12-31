# TripAdvisor → Yelp 反向迁移

源域完成 4 轮尝试，使用[保留版 v5](versions/v1/lfs.py)。本域对照为 [Yelp v7](../../../benchmark/Yelp/versions/v7/lfs.py)。

各列依次给出迁移 / 本域测试结果，Δ 为迁移减本域，单位为百分点。覆盖率指聚合后给出标签的样本比例。弱标签和 TF-IDF + LR 均报告全量 Macro-F1，弃权计入真实类别的漏判。单类预测保留实际分数，跳过的训练记为 —。

| 聚合方式 | 覆盖率 | Δ | 弱标签 F1 | Δ | LR F1 | Δ | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/metrics.json) | 45.55% / 72.97% | -27.42 | 56.32% / 75.65% | -19.34 | 91.47% / 91.09% | +0.38 | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 46.37% / 76.39% | -30.03 | 56.54% / 73.01% | -16.47 | 91.77% / 86.13% | +5.64 | — |

## 非弃权样本数

| 聚合方式 | 训练集 | 测试集 | 本域弱标签 | 迁移 LR |
| --- | ---: | ---: | --- | --- |
| [simple_vote](versions/v1/simple_vote/weak_labels.csv) | 13,302 / 30,400 | 1,731 / 3,800 | [明细](../../../benchmark/Yelp/versions/v7/simple_vote/metrics.json) | [明细](versions/v1/simple_vote/tfidf_lr_results/metrics.json) |
| [Snorkel](versions/v1/Snorkel/weak_labels.csv) | 13,615 / 30,400 | 1,762 / 3,800 | [明细](../../../benchmark/Yelp/versions/v7/Snorkel/metrics.json) | [明细](versions/v1/Snorkel/tfidf_lr_results/metrics.json) |

## 各类样本数

| 聚合方式 | 类别 | 训练硬弱标签 | 测试弱标签 | 测试 LR 预测 |
| --- | --- | ---: | ---: | ---: |
| simple_vote | Negative | 6336 | 723 | 1773 |
| simple_vote | Positive | 6966 | 1008 | 2027 |
| Snorkel | Negative | 6565 | 745 | 1788 |
| Snorkel | Positive | 7050 | 1017 | 2012 |

## 规则触发情况

21 条规则中有 21 条在目标测试集投过票。下表按投票数列出前三条，准确率只统计该规则实际投票的样本。[全部规则](versions/v1/results/lf_quality.csv) · [逐行投票](versions/v1/results/lf_votes.csv)

| 规则 | 源验证准确率 | 目标测试投票数 | 目标测试覆盖率 | 目标测试准确率 |
| --- | ---: | ---: | ---: | ---: |
| `lf_pos_lexicon_net` | 96.92% | 838 | 22.05% | 88.54% |
| `lf_pos_location_comfort_lex` | 96.88% | 497 | 13.08% | 89.34% |
| `lf_neg_lexicon_net` | 87.18% | 273 | 7.18% | 95.24% |
