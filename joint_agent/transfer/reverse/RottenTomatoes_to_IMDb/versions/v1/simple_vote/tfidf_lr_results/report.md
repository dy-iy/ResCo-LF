# v1 / simple_vote / TF-IDF + LR

训练 17493/20000 条，移除弃权 2507 条。训练类别分布为 Negative 6740，Positive 10753。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 82.00% | 81.76% | 79.66% | 83.86% |
| test | 2500 | 81.52% | 81.18% | 78.67% | 83.70% |
