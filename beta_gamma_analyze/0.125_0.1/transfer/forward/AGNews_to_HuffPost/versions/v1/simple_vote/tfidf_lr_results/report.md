# v1 / simple_vote / TF-IDF + LR

训练 3605/13037 条，移除弃权 9432 条。训练类别分布为 World 1004，Sports 1022，Business 803，Sci/Tech 776。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 75.15% | 74.64% | 72.63% | 84.55% | 73.89% | 67.49% |
| test | 3724 | 77.15% | 76.73% | 76.87% | 85.24% | 76.15% | 68.67% |
