# v1 / simple_vote / TF-IDF + LR

训练 294/8526 条，移除弃权 8232 条。训练类别分布为 negative 123，positive 171。

使用词级 1–2 gram，按验证集 positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 51.36% | 37.54% | 8.16% | 66.92% |
| test | 1066 | 52.35% | 39.04% | 10.56% | 67.52% |
