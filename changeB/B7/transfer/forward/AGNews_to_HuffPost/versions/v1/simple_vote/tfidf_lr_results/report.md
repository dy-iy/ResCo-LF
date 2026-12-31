# v1 / simple_vote / TF-IDF + LR

训练 3885/13037 条，移除弃权 9152 条。训练类别分布为 World 899，Sports 1298，Business 669，Sci/Tech 1019。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 69.99% | 69.81% | 74.29% | 83.45% | 56.49% | 65.00% |
| test | 3724 | 72.96% | 72.98% | 78.20% | 84.77% | 61.68% | 67.28% |
