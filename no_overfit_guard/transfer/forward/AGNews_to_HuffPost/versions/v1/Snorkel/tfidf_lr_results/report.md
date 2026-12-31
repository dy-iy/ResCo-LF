# v1 / Snorkel / TF-IDF + LR

训练 5132/13037 条，移除弃权 7905 条。训练类别分布为 World 663，Sports 2051，Business 1192，Sci/Tech 1226。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 70.10% | 68.74% | 62.36% | 80.38% | 66.67% | 65.57% |
| test | 3724 | 71.46% | 70.33% | 65.77% | 81.30% | 68.46% | 65.81% |
