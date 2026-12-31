# v1 / Snorkel / TF-IDF + LR

训练 3241/13037 条，移除弃权 9796 条。训练类别分布为 World 618，Sports 1093，Business 736，Sci/Tech 794。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 71.39% | 70.99% | 69.86% | 81.97% | 66.84% | 65.29% |
| test | 3724 | 73.76% | 73.50% | 73.91% | 83.61% | 70.02% | 66.49% |
