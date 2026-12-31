# v1 / simple_vote / TF-IDF + LR

训练 1467/14000 条，移除弃权 12533 条。训练类别分布为 not sexist 1261，sexist 206。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 77.10% | 49.71% | 86.82% | 12.60% |
| test | 4000 | 77.08% | 49.61% | 86.81% | 12.42% |
