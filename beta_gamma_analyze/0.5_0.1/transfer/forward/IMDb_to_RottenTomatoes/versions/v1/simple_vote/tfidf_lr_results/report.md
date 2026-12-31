# v1 / simple_vote / TF-IDF + LR

训练 1018/8526 条，移除弃权 7508 条。训练类别分布为 negative 500，positive 518。

使用词级 1–2 gram，按验证集 positive F1 选择 C=0.1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 59.62% | 54.58% | 39.44% | 69.72% |
| test | 1066 | 58.72% | 53.99% | 39.23% | 68.75% |
