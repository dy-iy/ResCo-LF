# v1 / Snorkel / TF-IDF + LR

训练 13370/30400 条，移除弃权 17030 条。训练类别分布为 Negative 6869，Positive 6501。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.89% | 87.89% | 88.05% | 87.73% |
| test | 3800 | 89.53% | 89.52% | 89.39% | 89.66% |
