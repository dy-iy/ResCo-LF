# v1 / simple_vote / TF-IDF + LR

训练 4329/13037 条，移除弃权 8708 条。训练类别分布为 World 984，Sports 1285，Business 819，Sci/Tech 1241。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 72.30% | 72.75% | 77.16% | 85.55% | 63.64% | 64.66% |
| test | 3724 | 72.82% | 73.40% | 77.78% | 84.57% | 66.12% | 65.15% |
