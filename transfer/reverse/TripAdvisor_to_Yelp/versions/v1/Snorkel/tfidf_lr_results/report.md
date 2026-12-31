# v1 / Snorkel / TF-IDF + LR

训练 13615/30400 条，移除弃权 16785 条。训练类别分布为 Negative 6565，Positive 7050。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.82% | 89.81% | 89.61% | 90.02% |
| test | 3800 | 91.79% | 91.77% | 91.34% | 92.19% |
