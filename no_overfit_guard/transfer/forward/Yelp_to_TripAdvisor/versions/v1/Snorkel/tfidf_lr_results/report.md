# v1 / Snorkel / TF-IDF + LR

训练 11719/12815 条，移除弃权 1096 条。训练类别分布为 negative 1367，positive 10352。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 90.87% | 79.80% | 64.84% | 94.76% |
| test | 3662 | 91.02% | 80.40% | 65.98% | 94.82% |
