# v1 / simple_vote / TF-IDF + LR

训练 10982/12815 条，移除弃权 1833 条。训练类别分布为 negative 1598，positive 9384。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 92.95% | 85.88% | 75.89% | 95.87% |
| test | 3662 | 94.07% | 88.61% | 80.71% | 96.50% |
