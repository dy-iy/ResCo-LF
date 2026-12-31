# v1 / simple_vote / TF-IDF + LR

训练 490/14000 条，移除弃权 13510 条。训练类别分布为 not sexist 158，sexist 332。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 27.05% | 23.96% | 8.64% | 39.28% |
| test | 4000 | 26.60% | 23.30% | 7.38% | 39.21% |
