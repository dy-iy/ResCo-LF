# v1 / simple_vote / TF-IDF + LR

训练 13020/30400 条，移除弃权 17380 条。训练类别分布为 Negative 6498，Positive 6522。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 88.21% | 88.21% | 88.17% | 88.25% |
| test | 3800 | 89.92% | 89.91% | 89.63% | 90.20% |
