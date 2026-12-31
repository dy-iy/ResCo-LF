# v1 / simple_vote / TF-IDF + LR

训练 47111/96000 条，移除弃权 48889 条。训练类别分布为 World 16017，Sports 7990，Business 14764，Sci/Tech 8340。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 12000 | 80.46% | 79.88% | 81.43% | 91.14% | 75.23% | 71.71% |
| test | 12000 | 81.62% | 81.54% | 84.27% | 91.54% | 76.94% | 73.41% |
