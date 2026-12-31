# Rotten Tomatoes → IMDb 反向迁移

源域完成 4 轮尝试，使用[保留版 v4](versions/v1/lfs.py)。本域对照为 [IMDb v4](../../../benchmark/IMDb/versions/v4/lfs.py)。

各列依次给出迁移 / 本域测试结果，Δ 为迁移减本域，单位为百分点。覆盖率指聚合后给出标签的样本比例。弱标签和 TF-IDF + LR 均报告全量 Macro-F1，弃权计入真实类别的漏判。单类预测保留实际分数，跳过的训练记为 —。

| 聚合方式 | 覆盖率 | Δ | 弱标签 F1 | Δ | LR F1 | Δ | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/metrics.json) | 79.96% / 71.16% | +8.80 | 71.53% / 71.75% | -0.22 | 80.06% / 86.31% | -6.25 | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 88.44% / 75.52% | +12.92 | 75.66% / 72.32% | +3.34 | 84.50% / 85.26% | -0.77 | — |

## 非弃权样本数

| 聚合方式 | 训练集 | 测试集 | 本域弱标签 | 迁移 LR |
| --- | ---: | ---: | --- | --- |
| [simple_vote](versions/v1/simple_vote/weak_labels.csv) | 15,960 / 20,000 | 1,999 / 2,500 | [明细](../../../benchmark/IMDb/versions/v4/simple_vote/metrics.json) | [明细](versions/v1/simple_vote/tfidf_lr_results/metrics.json) |
| [Snorkel](versions/v1/Snorkel/weak_labels.csv) | 17,708 / 20,000 | 2,211 / 2,500 | [明细](../../../benchmark/IMDb/versions/v4/Snorkel/metrics.json) | [明细](versions/v1/Snorkel/tfidf_lr_results/metrics.json) |

## 各类样本数

| 聚合方式 | 类别 | 训练硬弱标签 | 测试弱标签 | 测试 LR 预测 |
| --- | --- | ---: | ---: | ---: |
| simple_vote | Negative | 6279 | 796 | 856 |
| simple_vote | Positive | 9681 | 1203 | 1644 |
| Snorkel | Negative | 8266 | 1052 | 1090 |
| Snorkel | Positive | 9442 | 1159 | 1410 |

## 规则触发情况

18 条规则中有 18 条在目标测试集投过票。下表按投票数列出前三条，准确率只统计该规则实际投票的样本。[全部规则](versions/v1/results/lf_quality.csv) · [逐行投票](versions/v1/results/lf_votes.csv)

| 规则 | 源验证准确率 | 目标测试投票数 | 目标测试覆盖率 | 目标测试准确率 |
| --- | ---: | ---: | ---: | ---: |
| `lf_pos_lexicon_balance` | 74.19% | 1237 | 49.48% | 66.77% |
| `lf_neg_dismiss_sentiment` | 94.64% | 725 | 29.00% | 90.21% |
| `lf_pos_craft_lexicon` | 88.10% | 475 | 19.00% | 63.58% |
