# v1 / simple_vote / TF-IDF + LR

训练 572/8526 条，移除弃权 7954 条。训练类别分布为 negative 371，positive 201。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 57.18% | 50.51% | 68.68% | 32.34% |
| test | 1066 | 58.44% | 52.43% | 69.34% | 35.52% |
