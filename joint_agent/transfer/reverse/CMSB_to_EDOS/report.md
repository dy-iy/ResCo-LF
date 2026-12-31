# CMSB → EDOS · joint_agent

源域完成四轮尝试，使用[保留版 v5](versions/v1/lfs.py) 的 22 条规则，其中 18 条在目标测试集投过票。

| 聚合方式 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/report.md) · [LR](versions/v1/simple_vote/tfidf_lr_results/report.md) | 44.87% | 10.17% | 12.02% | 75.68% | 49.61% | — |
| [Snorkel](versions/v1/Snorkel/report.md) · [LR](versions/v1/Snorkel/tfidf_lr_results/report.md) | 40.57% | 10.27% | 8.23% | 68.86% | 43.10% | LR 仅预测 not sexist |

F1 均为全量 Macro-F1。弃权计入真实类漏判。

| 聚合方式 | 训练弱标签数 | 测试弱标签数 | LR 所选 C |
| --- | ---: | ---: | ---: |
| simple_vote | 1467/14000 | 407/4000 | 10.0 |
| Snorkel | 1477/14000 | 411/4000 | 0.1 |

[规则诊断](versions/v1/results/lf_quality.csv) · [投票矩阵](versions/v1/results/lf_votes.csv) · [机器可读指标](summary.json) · [双向汇总](../../report.md)
