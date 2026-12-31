# v1 / simple_vote / TF-IDF + LR

训练 10767/12815 条，移除弃权 2048 条。训练类别分布为 negative 733，positive 10034。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 87.65% | 69.35% | 45.67% | 93.03% |
| test | 3662 | 87.82% | 70.08% | 47.03% | 93.12% |
