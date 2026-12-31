# v1 / simple_vote / TF-IDF + LR

训练 10225/12815 条，移除弃权 2590 条。训练类别分布为 negative 1087，positive 9138。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 90.16% | 77.87% | 61.37% | 94.36% |
| test | 3662 | 90.44% | 79.02% | 63.54% | 94.50% |
