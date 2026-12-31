# v1 / simple_vote / TF-IDF + LR

训练 4815/13037 条，移除弃权 8222 条。训练类别分布为 World 1328，Sports 1623，Business 411，Sci/Tech 1453。

使用词级 1–2 gram，按验证集 Macro-F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | World F1 | Sports F1 | Business F1 | Sci/Tech F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 1863 | 64.14% | 62.18% | 72.42% | 85.44% | 29.72% | 61.13% |
| test | 3724 | 64.12% | 62.22% | 71.72% | 83.19% | 31.84% | 62.14% |
