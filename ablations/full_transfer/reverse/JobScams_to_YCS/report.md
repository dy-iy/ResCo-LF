# JobScams → YCS · full

源域完成四轮尝试，使用[保留版 v5](versions/v1/lfs.py) 的 14 条规则，其中 4 条在目标测试集投过票。

| 聚合方式 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/report.md) · [LR](versions/v1/simple_vote/tfidf_lr_results/report.md) | 53.70% | 9.86% | 2.84% | 15.87% | 35.71% | LR 仅预测 no collusion scam |
| [Snorkel](versions/v1/Snorkel/report.md) · [LR](versions/v1/Snorkel/tfidf_lr_results/report.md) | 49.03% | 10.17% | 1.78% | 10.77% | 35.71% | LR 仅预测 no collusion scam |

F1 均为全量 Macro-F1。弃权计入真实类漏判。

| 聚合方式 | 训练弱标签数 | 测试弱标签数 | LR 所选 C |
| --- | ---: | ---: | ---: |
| simple_vote | 109/1256 | 63/639 | 0.1 |
| Snorkel | 112/1256 | 65/639 | 0.1 |

[规则诊断](versions/v1/results/lf_quality.csv) · [投票矩阵](versions/v1/results/lf_votes.csv) · [机器可读指标](summary.json) · [双向汇总](../../report.md)
