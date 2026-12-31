# v1 / simple_vote / TF-IDF + LR

训练 38437/96000 条，移除弃权 57563 条。训练类别分布为 World 13317，Sports 7377，Business 9816，Sci/Tech 7927。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 12000 | 80.31% | 79.76% | 82.16% | 90.50% | 74.26% | 72.10% |
| test | 12000 | 81.16% | 81.07% | 84.26% | 91.07% | 76.29% | 72.65% |
