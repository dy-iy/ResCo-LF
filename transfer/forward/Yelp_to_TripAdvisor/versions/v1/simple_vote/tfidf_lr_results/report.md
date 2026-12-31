# v1 / simple_vote / TF-IDF + LR

训练 10820/12815 条，移除弃权 1995 条。训练类别分布为 negative 1135，positive 9685。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 90.55% | 79.00% | 63.42% | 94.57% |
| test | 3662 | 91.07% | 80.49% | 66.11% | 94.86% |
