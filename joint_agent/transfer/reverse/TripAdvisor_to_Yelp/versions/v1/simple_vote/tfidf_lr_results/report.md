# v1 / simple_vote / TF-IDF + LR

训练 13175/30400 条，移除弃权 17225 条。训练类别分布为 Negative 7458，Positive 5717。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.21% | 87.16% | 87.93% | 86.39% |
| test | 3800 | 89.68% | 89.68% | 89.82% | 89.54% |
