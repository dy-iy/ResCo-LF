# v1 / simple_vote / TF-IDF + LR

训练 44180/96000 条，移除弃权 51820 条。训练类别分布为 World 14023，Sports 7335，Business 13326，Sci/Tech 9496。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 12000 | 79.22% | 78.85% | 80.21% | 89.17% | 73.77% | 72.24% |
| test | 12000 | 80.27% | 80.31% | 83.08% | 89.98% | 74.90% | 73.28% |
