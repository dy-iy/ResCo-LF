# v1 / simple_vote / TF-IDF + LR

训练 2973/13037 条，移除弃权 10064 条。训练类别分布为 World 693，Sports 1054，Business 374，Sci/Tech 852。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 63.12% | 61.57% | 71.28% | 81.18% | 33.78% | 60.05% |
| test | 3724 | 65.39% | 64.17% | 74.10% | 82.57% | 38.12% | 61.88% |
