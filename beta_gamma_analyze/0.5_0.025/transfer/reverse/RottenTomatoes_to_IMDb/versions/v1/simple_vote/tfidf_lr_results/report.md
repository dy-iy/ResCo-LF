# v1 / simple_vote / TF-IDF + LR

训练 18071/20000 条，移除弃权 1929 条。训练类别分布为 Negative 5092，Positive 12979。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 73.24% | 71.48% | 64.40% | 78.56% |
| test | 2500 | 71.84% | 69.73% | 61.74% | 77.72% |
