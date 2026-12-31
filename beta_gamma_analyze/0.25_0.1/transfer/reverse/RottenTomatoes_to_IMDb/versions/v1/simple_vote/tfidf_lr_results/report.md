# v1 / simple_vote / TF-IDF + LR

训练 16741/20000 条，移除弃权 3259 条。训练类别分布为 Negative 6376，Positive 10365。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 81.88% | 81.57% | 79.17% | 83.96% |
| test | 2500 | 80.60% | 80.21% | 77.45% | 82.98% |
