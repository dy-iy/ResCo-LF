# v1 / simple_vote / TF-IDF + LR

训练 3276/13037 条，移除弃权 9761 条。训练类别分布为 World 648，Sports 1154，Business 646，Sci/Tech 828。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 69.99% | 69.55% | 69.27% | 81.23% | 63.25% | 64.46% |
| test | 3724 | 71.16% | 70.94% | 72.56% | 82.63% | 63.80% | 64.75% |
