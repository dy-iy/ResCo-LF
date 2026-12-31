# v1 / simple_vote / TF-IDF + LR

训练 13343/30400 条，移除弃权 17057 条。训练类别分布为 Negative 7346，Positive 5997。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.79% | 87.76% | 88.36% | 87.16% |
| test | 3800 | 90.08% | 90.08% | 90.16% | 90.00% |
