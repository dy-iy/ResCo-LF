# v1 / Snorkel / TF-IDF + LR

训练 15627/30400 条，移除弃权 14773 条。训练类别分布为 Negative 9575，Positive 6052。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 86.18% | 86.06% | 87.38% | 84.73% |
| test | 3800 | 87.08% | 87.05% | 87.70% | 86.40% |
