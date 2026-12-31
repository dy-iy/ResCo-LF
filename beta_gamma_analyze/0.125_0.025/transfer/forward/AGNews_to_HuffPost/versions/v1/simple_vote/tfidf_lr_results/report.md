# v1 / simple_vote / TF-IDF + LR

训练 3501/13037 条，移除弃权 9536 条。训练类别分布为 World 757，Sports 1224，Business 483，Sci/Tech 1037。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 64.20% | 63.56% | 73.09% | 81.83% | 39.90% | 59.41% |
| test | 3724 | 67.00% | 66.55% | 75.58% | 83.39% | 45.14% | 62.09% |
