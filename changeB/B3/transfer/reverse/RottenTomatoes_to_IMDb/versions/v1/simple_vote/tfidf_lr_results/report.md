# v1 / simple_vote / TF-IDF + LR

训练 16290/20000 条，移除弃权 3710 条。训练类别分布为 Negative 4420，Positive 11870。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 72.40% | 70.40% | 62.70% | 78.10% |
| test | 2500 | 69.32% | 66.45% | 56.64% | 76.26% |
