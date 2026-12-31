# v1 / simple_vote / TF-IDF + LR

训练 15960/20000 条，移除弃权 4040 条。训练类别分布为 Negative 6279，Positive 9681。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 82.28% | 81.96% | 79.56% | 84.36% |
| test | 2500 | 80.56% | 80.06% | 76.92% | 83.21% |
