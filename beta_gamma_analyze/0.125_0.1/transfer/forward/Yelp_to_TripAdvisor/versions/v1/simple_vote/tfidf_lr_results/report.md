# v1 / simple_vote / TF-IDF + LR

训练 8966/12815 条，移除弃权 3849 条。训练类别分布为 negative 1137，positive 7829。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 92.84% | 85.39% | 74.95% | 95.82% |
| test | 3662 | 93.58% | 87.25% | 78.26% | 96.24% |
