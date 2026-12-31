# v1 / Snorkel / TF-IDF + LR

训练 4503/13037 条，移除弃权 8534 条。训练类别分布为 World 984，Sports 1322，Business 929，Sci/Tech 1268。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 72.52% | 72.95% | 76.32% | 85.21% | 65.62% | 64.64% |
| test | 3724 | 73.01% | 73.60% | 77.63% | 84.84% | 67.22% | 64.71% |
