# v1 / Snorkel / TF-IDF + LR

训练 3063/13037 条，移除弃权 9974 条。训练类别分布为 World 651，Sports 1110，Business 467，Sci/Tech 835。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 67.10% | 66.55% | 73.12% | 83.61% | 47.14% | 62.32% |
| test | 3724 | 67.59% | 67.37% | 75.14% | 82.33% | 50.12% | 61.89% |
