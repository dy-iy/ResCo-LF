# v1 / simple_vote / TF-IDF + LR

训练 381/8526 条，移除弃权 8145 条。训练类别分布为 negative 134，positive 247。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 56.90% | 49.32% | 29.71% | 68.92% |
| test | 1066 | 55.82% | 47.28% | 26.06% | 68.49% |
