# v1 / simple_vote / TF-IDF + LR

训练 9855/12815 条，移除弃权 2960 条。训练类别分布为 negative 1235，positive 8620。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 91.42% | 81.79% | 68.54% | 95.03% |
| test | 3662 | 92.71% | 85.10% | 74.45% | 95.75% |
