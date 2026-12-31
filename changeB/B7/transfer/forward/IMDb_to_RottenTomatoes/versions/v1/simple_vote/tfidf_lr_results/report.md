# v1 / simple_vote / TF-IDF + LR

训练 343/8526 条，移除弃权 8183 条。训练类别分布为 negative 204，positive 139。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 59.25% | 55.12% | 68.73% | 41.51% |
| test | 1066 | 58.82% | 54.82% | 68.26% | 41.39% |
