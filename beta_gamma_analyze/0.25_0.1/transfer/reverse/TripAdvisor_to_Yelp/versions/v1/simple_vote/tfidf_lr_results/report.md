# v1 / simple_vote / TF-IDF + LR

训练 15067/30400 条，移除弃权 15333 条。训练类别分布为 Negative 6840，Positive 8227。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 88.97% | 88.91% | 88.11% | 89.72% |
| test | 3800 | 91.16% | 91.06% | 90.15% | 91.98% |
