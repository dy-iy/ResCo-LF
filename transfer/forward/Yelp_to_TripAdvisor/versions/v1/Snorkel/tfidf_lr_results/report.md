# v1 / Snorkel / TF-IDF + LR

训练 11176/12815 条，移除弃权 1639 条。训练类别分布为 negative 630，positive 10546。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 85.19% | 59.36% | 26.95% | 91.76% |
| test | 3662 | 85.17% | 59.33% | 26.92% | 91.75% |
