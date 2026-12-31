# v1 / Snorkel / TF-IDF + LR

训练 11509/12815 条，移除弃权 1306 条。训练类别分布为 negative 754，positive 10755。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 85.68% | 61.53% | 31.05% | 92.01% |
| test | 3662 | 86.37% | 64.48% | 36.59% | 92.37% |
