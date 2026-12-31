# v1 / simple_vote / TF-IDF + LR

训练 16879/20000 条，移除弃权 3121 条。训练类别分布为 Negative 5971，Positive 10908。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 79.32% | 78.82% | 75.58% | 82.07% |
| test | 2500 | 78.24% | 77.56% | 73.67% | 81.46% |
