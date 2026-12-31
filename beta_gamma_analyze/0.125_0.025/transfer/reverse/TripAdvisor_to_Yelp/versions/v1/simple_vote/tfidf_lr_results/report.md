# v1 / simple_vote / TF-IDF + LR

训练 13546/30400 条，移除弃权 16854 条。训练类别分布为 Negative 6936，Positive 6610。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 88.74% | 88.73% | 88.92% | 88.55% |
| test | 3800 | 91.00% | 91.00% | 90.83% | 91.16% |
