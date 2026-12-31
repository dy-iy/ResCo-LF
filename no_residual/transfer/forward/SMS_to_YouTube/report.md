# SMS → YouTube · no_residual

源域完成四轮尝试，使用[保留版 v4](versions/v1/lfs.py) 的 17 条规则，其中 8 条在目标测试集投过票。

| 聚合方式 | 源域弱标 F1 | 目标覆盖率 | 目标弱标 F1 | 已覆盖准确率 | 目标 LR F1 | 备注 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [simple_vote](versions/v1/simple_vote/report.md) · [LR](versions/v1/simple_vote/tfidf_lr_results/report.md) | 88.21% | 46.40% | 16.13% | 34.48% | 34.55% | 弱标签 仅预测 ham。LR 仅预测 ham |
| [Snorkel](versions/v1/Snorkel/report.md) · [LR](versions/v1/Snorkel/tfidf_lr_results/report.md) | 88.22% | 46.40% | 21.41% | 38.79% | 38.20% | — |

F1 均为全量 Macro-F1。弃权计入真实类漏判。

| 聚合方式 | 训练弱标签数 | 测试弱标签数 | LR 所选 C |
| --- | ---: | ---: | ---: |
| simple_vote | 631/1686 | 116/250 | 0.1 |
| Snorkel | 631/1686 | 116/250 | 1.0 |

[规则诊断](versions/v1/results/lf_quality.csv) · [投票矩阵](versions/v1/results/lf_votes.csv) · [机器可读指标](summary.json) · [双向汇总](../../report.md)
