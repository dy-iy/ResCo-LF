# v1 / simple_vote / TF-IDF + LR

训练 15150/30400 条，移除弃权 15250 条。训练类别分布为 Negative 8921，Positive 6229。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 86.16% | 86.06% | 87.22% | 84.90% |
| test | 3800 | 88.24% | 88.22% | 88.65% | 87.80% |
