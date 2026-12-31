# v1 / simple_vote / TF-IDF + LR

训练 307/8526 条，移除弃权 8219 条。训练类别分布为 negative 155，positive 152。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 60.66% | 59.95% | 65.29% | 54.60% |
| test | 1066 | 60.23% | 59.42% | 65.13% | 53.71% |
