# v1 / simple_vote / TF-IDF + LR

训练 15937/20000 条，移除弃权 4063 条。训练类别分布为 Negative 5523，Positive 10414。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 78.72% | 78.10% | 74.40% | 81.79% |
| test | 2500 | 77.44% | 76.64% | 72.33% | 80.96% |
