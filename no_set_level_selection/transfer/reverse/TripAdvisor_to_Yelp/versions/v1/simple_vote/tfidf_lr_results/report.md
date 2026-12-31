# v1 / simple_vote / TF-IDF + LR

训练 12290/30400 条，移除弃权 18110 条。训练类别分布为 Negative 7731，Positive 4559。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 84.34% | 84.17% | 85.80% | 82.55% |
| test | 3800 | 86.39% | 86.34% | 87.18% | 85.51% |
