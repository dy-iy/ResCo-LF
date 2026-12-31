# v1 / simple_vote / TF-IDF + LR

训练 46227/96000 条，移除弃权 49773 条。训练类别分布为 World 14972，Sports 7336，Business 14654，Sci/Tech 9265。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 12000 | 79.25% | 78.62% | 82.80% | 90.00% | 73.41% | 68.28% |
| test | 12000 | 79.27% | 79.19% | 84.18% | 89.30% | 74.31% | 68.98% |
