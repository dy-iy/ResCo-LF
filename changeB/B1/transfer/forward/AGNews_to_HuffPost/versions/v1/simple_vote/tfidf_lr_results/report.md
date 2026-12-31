# v1 / simple_vote / TF-IDF + LR

训练 2760/13037 条，移除弃权 10277 条。训练类别分布为 World 818，Sports 1150，Business 223，Sci/Tech 569。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 56.84% | 52.97% | 64.26% | 68.80% | 19.16% | 59.67% |
| test | 3724 | 57.14% | 53.37% | 66.83% | 68.23% | 18.88% | 59.54% |
