# v1 / simple_vote / TF-IDF + LR

训练 17222/20000 条，移除弃权 2778 条。训练类别分布为 Negative 7369，Positive 9853。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.64% | 85.53% | 84.29% | 86.78% |
| test | 2500 | 83.76% | 83.57% | 81.83% | 85.32% |
