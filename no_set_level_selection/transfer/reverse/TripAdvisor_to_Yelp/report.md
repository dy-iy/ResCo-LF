# TripAdvisor → Yelp · no_set_level_selection

源域完成四轮尝试，使用[保留版 v5](versions/v1/lfs.py) 的 20 条规则，其中 20 条在目标测试集投过票。

| 聚合方式 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/report.md) · [LR](versions/v1/simple_vote/tfidf_lr_results/report.md) | 82.03% | 42.50% | 55.59% | 93.13% | 86.34% | — |
| [Snorkel](versions/v1/Snorkel/report.md) · [LR](versions/v1/Snorkel/tfidf_lr_results/report.md) | 82.48% | 43.03% | 55.63% | 92.42% | 86.01% | — |

F1 均为全量 Macro-F1。弃权计入真实类漏判。

| 聚合方式 | 训练弱标签数 | 测试弱标签数 | LR 所选 C |
| --- | ---: | ---: | ---: |
| simple_vote | 12290/30400 | 1615/3800 | 10.0 |
| Snorkel | 12506/30400 | 1635/3800 | 10.0 |

[规则诊断](versions/v1/results/lf_quality.csv) · [投票矩阵](versions/v1/results/lf_votes.csv) · [机器可读指标](summary.json) · [双向汇总](../../report.md)
