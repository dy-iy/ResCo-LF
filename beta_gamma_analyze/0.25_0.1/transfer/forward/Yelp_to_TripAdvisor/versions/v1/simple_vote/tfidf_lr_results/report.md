# v1 / simple_vote / TF-IDF + LR

训练 11319/12815 条，移除弃权 1496 条。训练类别分布为 negative 1422，positive 9897。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 91.75% | 82.42% | 69.62% | 95.23% |
| test | 3662 | 92.71% | 84.91% | 74.05% | 95.76% |
