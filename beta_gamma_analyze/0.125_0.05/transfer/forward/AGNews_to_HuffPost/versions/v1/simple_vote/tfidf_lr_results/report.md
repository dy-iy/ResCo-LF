# v1 / simple_vote / TF-IDF + LR

训练 3413/13037 条，移除弃权 9624 条。训练类别分布为 World 775，Sports 1484，Business 401，Sci/Tech 753。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 62.64% | 61.02% | 70.96% | 73.99% | 37.39% | 61.74% |
| test | 3724 | 64.90% | 63.70% | 74.38% | 74.53% | 42.02% | 63.86% |
