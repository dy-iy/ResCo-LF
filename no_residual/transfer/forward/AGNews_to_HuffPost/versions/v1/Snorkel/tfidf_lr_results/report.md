# v1 / Snorkel / TF-IDF + LR

训练 5039/13037 条，移除弃权 7998 条。训练类别分布为 World 982，Sports 1836，Business 976，Sci/Tech 1245。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 72.84% | 72.56% | 72.76% | 84.98% | 67.30% | 65.20% |
| test | 3724 | 74.46% | 74.27% | 75.51% | 83.80% | 69.96% | 67.81% |
