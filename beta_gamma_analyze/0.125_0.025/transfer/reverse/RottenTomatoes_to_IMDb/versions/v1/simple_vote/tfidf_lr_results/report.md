# v1 / simple_vote / TF-IDF + LR

训练 16757/20000 条，移除弃权 3243 条。训练类别分布为 Negative 5939，Positive 10818。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 80.08% | 79.56% | 76.29% | 82.83% |
| test | 2500 | 78.88% | 78.20% | 74.37% | 82.04% |
