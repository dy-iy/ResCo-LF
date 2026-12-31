# v1 / simple_vote / TF-IDF + LR

训练 10736/12815 条，移除弃权 2079 条。训练类别分布为 negative 1366，positive 9370。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 92.19% | 83.84% | 72.23% | 95.45% |
| test | 3662 | 92.76% | 85.40% | 75.02% | 95.77% |
