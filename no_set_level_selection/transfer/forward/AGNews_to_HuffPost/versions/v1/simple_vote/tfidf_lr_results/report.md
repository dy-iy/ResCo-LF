# v1 / simple_vote / TF-IDF + LR

训练 3009/13037 条，移除弃权 10028 条。训练类别分布为 World 652，Sports 1086，Business 443，Sci/Tech 828。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 66.29% | 65.48% | 73.43% | 83.62% | 43.22% | 61.67% |
| test | 3724 | 67.29% | 66.97% | 74.90% | 82.61% | 48.67% | 61.69% |
