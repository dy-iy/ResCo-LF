# v1 / simple_vote / TF-IDF + LR

训练 13397/30400 条，移除弃权 17003 条。训练类别分布为 Negative 7606，Positive 5791。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.47% | 87.43% | 88.18% | 86.68% |
| test | 3800 | 89.95% | 89.95% | 90.08% | 89.81% |
