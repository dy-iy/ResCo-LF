# v1 / Snorkel / TF-IDF + LR

训练 18705/20000 条，移除弃权 1295 条。训练类别分布为 Negative 9137，Positive 9568。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 87.08% | 87.08% | 87.02% | 87.14% |
| test | 2500 | 86.16% | 86.15% | 85.75% | 86.55% |
