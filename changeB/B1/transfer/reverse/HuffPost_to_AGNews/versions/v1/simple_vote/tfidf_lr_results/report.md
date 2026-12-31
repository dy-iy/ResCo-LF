# v1 / simple_vote / TF-IDF + LR

训练 34289/96000 条，移除弃权 61711 条。训练类别分布为 World 8772，Sports 12045，Business 8098，Sci/Tech 5374。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 12000 | 76.33% | 74.57% | 83.89% | 83.51% | 71.92% | 58.96% |
| test | 12000 | 77.75% | 76.56% | 85.25% | 85.30% | 75.52% | 60.17% |
