# v1 / simple_vote / TF-IDF + LR

训练 4931/13037 条，移除弃权 8106 条。训练类别分布为 World 674，Sports 1955，Business 1076，Sci/Tech 1226。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 71.34% | 70.20% | 65.07% | 80.69% | 68.53% | 66.52% |
| test | 3724 | 71.83% | 70.96% | 67.91% | 81.55% | 68.66% | 65.71% |
