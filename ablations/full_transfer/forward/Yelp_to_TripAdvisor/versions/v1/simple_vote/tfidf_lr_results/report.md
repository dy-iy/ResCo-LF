# v1 / simple_vote / TF-IDF + LR

训练 9504/12815 条，移除弃权 3311 条。训练类别分布为 negative 1241，positive 8263。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 92.30% | 83.96% | 72.41% | 95.52% |
| test | 3662 | 92.95% | 85.70% | 75.52% | 95.89% |
