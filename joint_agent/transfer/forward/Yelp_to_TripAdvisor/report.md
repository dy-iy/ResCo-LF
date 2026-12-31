# Yelp → TripAdvisor · joint_agent

源域完成四轮尝试，使用[保留版 v4](versions/v1/lfs.py) 的 18 条规则，其中 17 条在目标测试集投过票。

| 聚合方式 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/report.md) · [LR](versions/v1/simple_vote/tfidf_lr_results/report.md) | 68.18% | 72.83% | 65.90% | 94.49% | 73.97% | — |
| [Snorkel](versions/v1/Snorkel/report.md) · [LR](versions/v1/Snorkel/tfidf_lr_results/report.md) | 67.48% | 73.84% | 64.72% | 93.64% | 69.22% | — |

F1 均为全量 Macro-F1。弃权计入真实类漏判。

| 聚合方式 | 训练弱标签数 | 测试弱标签数 | LR 所选 C |
| --- | ---: | ---: | ---: |
| simple_vote | 9502/12815 | 2667/3662 | 10.0 |
| Snorkel | 9622/12815 | 2704/3662 | 10.0 |

[规则诊断](versions/v1/results/lf_quality.csv) · [投票矩阵](versions/v1/results/lf_votes.csv) · [机器可读指标](summary.json) · [双向汇总](../../report.md)
