# v1 / simple_vote / TF-IDF + LR

训练 4530/13037 条，移除弃权 8507 条。训练类别分布为 World 788，Sports 1779，Business 756，Sci/Tech 1207。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 69.14% | 68.81% | 71.60% | 79.03% | 60.19% | 64.41% |
| test | 3724 | 70.09% | 69.77% | 72.85% | 79.68% | 60.51% | 66.02% |
