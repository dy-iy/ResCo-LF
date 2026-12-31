# HuffPost → AGNews 反向迁移

源域完成 4 轮尝试，使用[保留版 v5](versions/v1/lfs.py)。本域对照为 [AGnews v7](../../../benchmark/AGnews/versions/v7/lfs.py)。

各列依次给出迁移 / 本域测试结果，Δ 为迁移减本域，单位为百分点。覆盖率指聚合后给出标签的样本比例。弱标签和 TF-IDF + LR 均报告全量 Macro-F1，弃权计入真实类别的漏判。单类预测保留实际分数，跳过的训练记为 —。

| 聚合方式 | 覆盖率 | Δ | 弱标签 F1 | Δ | LR F1 | Δ | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/metrics.json) | 43.28% / 52.45% | -9.17 | 53.17% / 62.00% | -8.84 | 83.14% / 85.41% | -2.26 | — |
| [Snorkel](versions/v1/Snorkel/metrics.json) | 44.62% / 54.73% | -10.12 | 53.51% / 62.15% | -8.64 | 83.09% / 85.03% | -1.94 | — |

## 非弃权样本数

| 聚合方式 | 训练集 | 测试集 | 本域弱标签 | 迁移 LR |
| --- | ---: | ---: | --- | --- |
| [simple_vote](versions/v1/simple_vote/weak_labels.csv) | 43,242 / 96,000 | 5,193 / 12,000 | [明细](../../../benchmark/AGnews/versions/v7/simple_vote/metrics.json) | [明细](versions/v1/simple_vote/tfidf_lr_results/metrics.json) |
| [Snorkel](versions/v1/Snorkel/weak_labels.csv) | 44,637 / 96,000 | 5,354 / 12,000 | [明细](../../../benchmark/AGnews/versions/v7/Snorkel/metrics.json) | [明细](versions/v1/Snorkel/tfidf_lr_results/metrics.json) |

## 各类样本数

| 聚合方式 | 类别 | 训练硬弱标签 | 测试弱标签 | 测试 LR 预测 |
| --- | --- | ---: | ---: | ---: |
| simple_vote | World | 12465 | 1411 | 2936 |
| simple_vote | Sports | 9033 | 1064 | 3035 |
| simple_vote | Business | 9592 | 1092 | 2601 |
| simple_vote | Sci/Tech | 12152 | 1626 | 3428 |
| Snorkel | World | 13272 | 1479 | 3027 |
| Snorkel | Sports | 9073 | 1075 | 3012 |
| Snorkel | Business | 9554 | 1080 | 2542 |
| Snorkel | Sci/Tech | 12738 | 1720 | 3419 |

## 规则触发情况

21 条规则中有 21 条在目标测试集投过票。下表按投票数列出前三条，准确率只统计该规则实际投票的样本。[全部规则](versions/v1/results/lf_quality.csv) · [逐行投票](versions/v1/results/lf_votes.csv)

| 规则 | 源验证准确率 | 目标测试投票数 | 目标测试覆盖率 | 目标测试准确率 |
| --- | ---: | ---: | ---: | ---: |
| `lf_tech_platform_research_lex` | 73.54% | 1632 | 13.60% | 79.84% |
| `lf_business_workforce_lex` | 96.83% | 895 | 7.46% | 76.20% |
| `lf_sports_play` | 97.89% | 602 | 5.02% | 97.01% |
