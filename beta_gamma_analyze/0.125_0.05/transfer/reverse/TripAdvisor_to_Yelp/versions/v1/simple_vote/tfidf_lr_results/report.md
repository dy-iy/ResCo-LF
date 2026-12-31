# v1 / simple_vote / TF-IDF + LR

训练 13975/30400 条，移除弃权 16425 条。训练类别分布为 Negative 7817，Positive 6158。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.08% | 87.03% | 87.83% | 86.23% |
| test | 3800 | 89.61% | 89.60% | 89.78% | 89.42% |
