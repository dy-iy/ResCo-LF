# v1 / simple_vote / TF-IDF + LR

训练 17491/20000 条，移除弃权 2509 条。训练类别分布为 Negative 6009，Positive 11482。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 79.00% | 78.34% | 74.55% | 82.12% |
| test | 2500 | 78.36% | 77.56% | 73.31% | 81.80% |
