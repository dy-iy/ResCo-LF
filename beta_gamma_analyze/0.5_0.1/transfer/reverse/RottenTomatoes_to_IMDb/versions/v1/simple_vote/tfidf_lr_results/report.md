# v1 / simple_vote / TF-IDF + LR

训练 16658/20000 条，移除弃权 3342 条。训练类别分布为 Negative 8243，Positive 8415。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.80% | 85.80% | 85.87% | 85.73% |
| test | 2500 | 85.28% | 85.28% | 85.13% | 85.43% |
