# v1 / simple_vote / TF-IDF + LR

训练 246/8526 条，移除弃权 8280 条。训练类别分布为 negative 109，positive 137。

使用词级 1–2 gram，按验证集 positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 53.33% | 41.68% | 15.62% | 67.75% |
| test | 1066 | 53.10% | 41.41% | 15.25% | 67.57% |
