# v1 / simple_vote / TF-IDF + LR

训练 13302/30400 条，移除弃权 17098 条。训练类别分布为 Negative 6336，Positive 6966。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.76% | 89.76% | 89.47% | 90.04% |
| test | 3800 | 91.50% | 91.47% | 91.00% | 91.95% |
