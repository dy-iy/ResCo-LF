# v1 / simple_vote / TF-IDF + LR

训练 10499/12815 条，移除弃权 2316 条。训练类别分布为 negative 715，positive 9784。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 86.94% | 66.68% | 40.69% | 92.66% |
| test | 3662 | 86.59% | 65.36% | 38.24% | 92.48% |
