# v1 / Snorkel / TF-IDF + LR

训练 19085/20000 条，移除弃权 915 条。训练类别分布为 Negative 8420，Positive 10665。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.32% | 85.24% | 84.13% | 86.34% |
| test | 2500 | 83.64% | 83.47% | 81.77% | 85.17% |
