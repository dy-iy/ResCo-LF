# v1 / simple_vote / TF-IDF + LR

训练 3661/13037 条，移除弃权 9376 条。训练类别分布为 World 756，Sports 1201，Business 682，Sci/Tech 1022。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 69.51% | 69.58% | 72.30% | 83.46% | 58.65% | 63.93% |
| test | 3724 | 72.21% | 72.43% | 75.04% | 84.37% | 64.48% | 65.83% |
