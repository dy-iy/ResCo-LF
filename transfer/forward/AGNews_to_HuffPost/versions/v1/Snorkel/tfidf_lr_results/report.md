# v1 / Snorkel / TF-IDF + LR

训练 3466/13037 条，移除弃权 9571 条。训练类别分布为 World 641，Sports 1191，Business 813，Sci/Tech 821。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 71.44% | 70.98% | 69.43% | 81.83% | 67.53% | 65.11% |
| test | 3724 | 73.42% | 73.08% | 73.03% | 84.33% | 69.67% | 65.28% |
