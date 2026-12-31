# v1 / Snorkel / TF-IDF + LR

训练 12506/30400 条，移除弃权 17894 条。训练类别分布为 Negative 7961，Positive 4545。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 84.21% | 84.02% | 85.75% | 82.30% |
| test | 3800 | 86.08% | 86.01% | 86.96% | 85.07% |
