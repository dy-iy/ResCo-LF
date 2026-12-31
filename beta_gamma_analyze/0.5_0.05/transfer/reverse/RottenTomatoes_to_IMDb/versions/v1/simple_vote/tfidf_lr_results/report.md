# v1 / simple_vote / TF-IDF + LR

训练 16907/20000 条，移除弃权 3093 条。训练类别分布为 Negative 6242，Positive 10665。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 81.84% | 81.46% | 78.82% | 84.10% |
| test | 2500 | 80.60% | 80.12% | 77.03% | 83.21% |
