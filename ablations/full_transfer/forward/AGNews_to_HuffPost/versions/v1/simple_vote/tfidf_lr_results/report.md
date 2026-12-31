# v1 / simple_vote / TF-IDF + LR

训练 3160/13037 条，移除弃权 9877 条。训练类别分布为 World 618，Sports 1066，Business 690，Sci/Tech 786。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 71.93% | 71.50% | 70.43% | 82.01% | 67.27% | 66.30% |
| test | 3724 | 74.14% | 73.89% | 74.16% | 83.83% | 70.21% | 67.38% |
