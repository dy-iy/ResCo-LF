# v1 / Snorkel / TF-IDF + LR

训练 9671/12815 条，移除弃权 3144 条。训练类别分布为 negative 619，positive 9052。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 86.50% | 64.95% | 37.47% | 92.43% |
| test | 3662 | 87.19% | 67.69% | 42.59% | 92.79% |
