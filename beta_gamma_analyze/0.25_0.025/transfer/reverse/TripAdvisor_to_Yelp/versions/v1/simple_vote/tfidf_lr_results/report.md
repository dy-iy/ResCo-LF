# v1 / simple_vote / TF-IDF + LR

训练 17971/30400 条，移除弃权 12429 条。训练类别分布为 Negative 8246，Positive 9725。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.87% | 89.84% | 89.33% | 90.36% |
| test | 3800 | 91.37% | 91.32% | 90.68% | 91.96% |
