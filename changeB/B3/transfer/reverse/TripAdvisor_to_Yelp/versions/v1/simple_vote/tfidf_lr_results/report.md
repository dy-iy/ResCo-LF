# v1 / simple_vote / TF-IDF + LR

训练 13257/30400 条，移除弃权 17143 条。训练类别分布为 Negative 6590，Positive 6667。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.66% | 89.66% | 89.58% | 89.74% |
| test | 3800 | 91.61% | 91.59% | 91.23% | 91.95% |
