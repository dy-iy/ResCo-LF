# v1 / simple_vote / TF-IDF + LR

训练 17053/20000 条，移除弃权 2947 条。训练类别分布为 Negative 5604，Positive 11449。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 78.32% | 77.55% | 73.38% | 81.71% |
| test | 2500 | 77.08% | 76.09% | 71.22% | 80.96% |
