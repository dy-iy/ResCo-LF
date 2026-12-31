# v1 / simple_vote / TF-IDF + LR

训练 36527/96000 条，移除弃权 59473 条。训练类别分布为 World 10656，Sports 7215，Business 8146，Sci/Tech 10510。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 12000 | 80.04% | 79.92% | 82.32% | 87.38% | 71.49% | 78.50% |
| test | 12000 | 79.49% | 79.70% | 84.62% | 86.30% | 70.14% | 77.73% |
