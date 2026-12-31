# v1 / simple_vote / TF-IDF + LR

训练 43242/96000 条，移除弃权 52758 条。训练类别分布为 World 12465，Sports 9033，Business 9592，Sci/Tech 12152。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 12000 | 82.38% | 81.91% | 84.00% | 92.70% | 74.28% | 76.67% |
| test | 12000 | 83.12% | 83.14% | 85.23% | 93.63% | 76.38% | 77.34% |
