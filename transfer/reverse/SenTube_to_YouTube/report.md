# SenTube → YouTube 反向迁移

源域完成 4 轮尝试，使用[保留版 v5](versions/v1/lfs.py)。本域对照为 [YouTube v5](../../../benchmark/YouTube/versions/v5/lfs.py)。

各列依次给出迁移 / 本域测试结果，Δ 为迁移减本域，单位为百分点。覆盖率指聚合后给出标签的样本比例。弱标签和 TF-IDF + LR 均报告全量 Macro-F1，弃权计入真实类别的漏判。单类预测保留实际分数，跳过的训练记为 —。

| 聚合方式 | 覆盖率 | Δ | 弱标签 F1 | Δ | LR F1 | Δ | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/metrics.json) | 34.00% / 74.80% | -40.80 | 40.33% / 82.88% | -42.55 | 71.12% / 93.09% | -21.98 | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 34.00% / 75.60% | -41.60 | 38.86% / 78.06% | -39.20 | 68.44% / 91.43% | -23.00 | — |

## 非弃权样本数

| 聚合方式 | 训练集 | 测试集 | 本域弱标签 | 迁移 LR |
| --- | ---: | ---: | --- | --- |
| [simple_vote](versions/v1/simple_vote/weak_labels.csv) | 551 / 1,686 | 85 / 250 | [明细](../../../benchmark/YouTube/versions/v5/simple_vote/metrics.json) | [明细](versions/v1/simple_vote/tfidf_lr_results/metrics.json) |
| [Snorkel](versions/v1/Snorkel/weak_labels.csv) | 558 / 1,686 | 85 / 250 | [明细](../../../benchmark/YouTube/versions/v5/Snorkel/metrics.json) | [明细](versions/v1/Snorkel/tfidf_lr_results/metrics.json) |

## 各类样本数

| 聚合方式 | 类别 | 训练硬弱标签 | 测试弱标签 | 测试 LR 预测 |
| --- | --- | ---: | ---: | ---: |
| simple_vote | ham | 418 | 63 | 197 |
| simple_vote | spam | 133 | 22 | 53 |
| Snorkel | ham | 424 | 65 | 202 |
| Snorkel | spam | 134 | 20 | 48 |

## 规则触发情况

24 条规则中有 12 条在目标测试集投过票。下表按投票数列出前三条，准确率只统计该规则实际投票的样本。[全部规则](versions/v1/results/lf_quality.csv) · [逐行投票](versions/v1/results/lf_votes.csv)

| 规则 | 源验证准确率 | 目标测试投票数 | 目标测试覆盖率 | 目标测试准确率 |
| --- | ---: | ---: | ---: | ---: |
| `lf_desire_short_comment` | 100.00% | 33 | 13.20% | 93.94% |
| `lf_topic_opinion_net` | 100.00% | 23 | 9.20% | 95.65% |
| `lf_personal_opinion_stance` | 100.00% | 14 | 5.60% | 42.86% |
