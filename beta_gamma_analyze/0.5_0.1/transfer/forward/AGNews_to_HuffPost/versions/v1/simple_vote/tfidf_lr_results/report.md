# v1 / simple_vote / TF-IDF + LR

训练 3254/13037 条，移除弃权 9783 条。训练类别分布为 World 692，Sports 1099，Business 542，Sci/Tech 921。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 69.57% | 69.44% | 71.52% | 83.06% | 59.45% | 63.74% |
| test | 3724 | 71.54% | 71.62% | 74.92% | 83.95% | 62.22% | 65.37% |
