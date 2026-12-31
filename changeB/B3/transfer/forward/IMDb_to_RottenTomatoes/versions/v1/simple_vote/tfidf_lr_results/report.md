# v1 / simple_vote / TF-IDF + LR

训练 328/8526 条，移除弃权 8198 条。训练类别分布为 negative 161，positive 167。

使用词级 1–2 gram，按验证集 positive F1 选择 C=0.1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 53.99% | 44.47% | 21.47% | 67.46% |
| test | 1066 | 55.16% | 45.64% | 22.90% | 68.39% |
