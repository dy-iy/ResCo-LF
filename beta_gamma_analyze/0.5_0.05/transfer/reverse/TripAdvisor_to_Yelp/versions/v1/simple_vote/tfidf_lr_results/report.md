# v1 / simple_vote / TF-IDF + LR

训练 14812/30400 条，移除弃权 15588 条。训练类别分布为 Negative 8286，Positive 6526。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 88.74% | 88.71% | 89.29% | 88.12% |
| test | 3800 | 91.03% | 91.03% | 91.05% | 91.00% |
