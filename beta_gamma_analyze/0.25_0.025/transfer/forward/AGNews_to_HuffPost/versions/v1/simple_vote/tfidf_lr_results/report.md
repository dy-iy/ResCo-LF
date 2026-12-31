# v1 / simple_vote / TF-IDF + LR

训练 3868/13037 条，移除弃权 9169 条。训练类别分布为 World 893，Sports 1188，Business 515，Sci/Tech 1272。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 63.50% | 62.96% | 69.91% | 85.23% | 38.16% | 58.53% |
| test | 3724 | 65.31% | 65.20% | 73.51% | 84.00% | 43.03% | 60.25% |
