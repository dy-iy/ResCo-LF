# v1 / simple_vote / TF-IDF + LR

训练 3372/13037 条，移除弃权 9665 条。训练类别分布为 World 641，Sports 1163，Business 751，Sci/Tech 817。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 72.09% | 71.61% | 69.86% | 82.30% | 68.21% | 66.09% |
| test | 3724 | 73.98% | 73.71% | 73.93% | 84.51% | 70.24% | 66.17% |
