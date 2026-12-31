# v1 / simple_vote / TF-IDF + LR

训练 44153/96000 条，移除弃权 51847 条。训练类别分布为 World 14120，Sports 7977，Business 13077，Sci/Tech 8979。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 12000 | 82.17% | 81.60% | 83.83% | 92.41% | 76.52% | 73.62% |
| test | 12000 | 82.31% | 82.21% | 85.32% | 92.32% | 77.52% | 73.67% |
