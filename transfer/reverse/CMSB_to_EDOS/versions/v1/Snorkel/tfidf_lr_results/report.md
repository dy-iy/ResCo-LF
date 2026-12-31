# v1 / Snorkel / TF-IDF + LR

训练 719/14000 条，移除弃权 13281 条。训练类别分布为 not sexist 708，sexist 11。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=0.1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 75.70% | 43.08% | 86.17% | 0.00% |
| test | 4000 | 75.75% | 43.10% | 86.20% | 0.00% |
