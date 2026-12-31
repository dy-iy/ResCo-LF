# v1 / simple_vote / TF-IDF + LR

训练 161/8526 条，移除弃权 8365 条。训练类别分布为 negative 57，positive 104。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 53.90% | 43.77% | 19.90% | 67.63% |
| test | 1066 | 52.81% | 41.73% | 16.31% | 67.15% |
