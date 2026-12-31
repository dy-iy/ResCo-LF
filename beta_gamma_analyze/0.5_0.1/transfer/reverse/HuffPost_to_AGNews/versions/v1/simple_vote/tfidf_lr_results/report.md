# v1 / simple_vote / TF-IDF + LR

训练 44128/96000 条，移除弃权 51872 条。训练类别分布为 World 13780，Sports 7465，Business 14529，Sci/Tech 8354。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 12000 | 79.44% | 78.94% | 81.17% | 89.40% | 74.30% | 70.87% |
| test | 12000 | 80.16% | 80.06% | 83.25% | 89.88% | 75.95% | 71.16% |
