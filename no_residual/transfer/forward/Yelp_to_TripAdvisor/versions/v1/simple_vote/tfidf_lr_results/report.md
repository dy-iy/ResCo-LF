# v1 / simple_vote / TF-IDF + LR

训练 11271/12815 条，移除弃权 1544 条。训练类别分布为 negative 882，positive 10389。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 87.54% | 69.08% | 45.19% | 92.97% |
| test | 3662 | 88.26% | 71.56% | 49.77% | 93.35% |
