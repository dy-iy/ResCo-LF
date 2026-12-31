# v1 / simple_vote / TF-IDF + LR

训练 15703/20000 条，移除弃权 4297 条。训练类别分布为 Negative 6649，Positive 9054。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 84.28% | 84.11% | 82.46% | 85.76% |
| test | 2500 | 82.64% | 82.38% | 80.22% | 84.53% |
