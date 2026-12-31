# v1 / simple_vote / TF-IDF + LR

训练 4844/13037 条，移除弃权 8193 条。训练类别分布为 World 982，Sports 1773，Business 887，Sci/Tech 1202。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 72.57% | 72.34% | 73.37% | 84.20% | 66.08% | 65.70% |
| test | 3724 | 74.25% | 74.09% | 75.59% | 83.80% | 69.00% | 67.97% |
