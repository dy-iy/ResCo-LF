# v1 / simple_vote / TF-IDF + LR

训练 17603/20000 条，移除弃权 2397 条。训练类别分布为 Negative 5701，Positive 11902。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 77.16% | 76.27% | 71.69% | 80.86% |
| test | 2500 | 76.92% | 75.93% | 71.05% | 80.81% |
