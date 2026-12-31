# v1 / simple_vote / TF-IDF + LR

训练 10296/12815 条，移除弃权 2519 条。训练类别分布为 negative 1545，positive 8751。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 93.17% | 86.40% | 76.81% | 95.99% |
| test | 3662 | 93.53% | 87.37% | 78.55% | 96.19% |
