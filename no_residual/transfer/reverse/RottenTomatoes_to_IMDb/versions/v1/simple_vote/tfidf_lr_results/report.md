# v1 / simple_vote / TF-IDF + LR

训练 16280/20000 条，移除弃权 3720 条。训练类别分布为 Negative 5910，Positive 10370。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 81.12% | 80.81% | 78.35% | 83.26% |
| test | 2500 | 79.24% | 78.80% | 75.74% | 81.86% |
