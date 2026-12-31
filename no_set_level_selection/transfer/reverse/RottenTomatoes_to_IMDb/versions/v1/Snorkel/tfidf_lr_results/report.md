# v1 / Snorkel / TF-IDF + LR

训练 18832/20000 条，移除弃权 1168 条。训练类别分布为 Negative 6699，Positive 12133。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 79.00% | 78.42% | 74.87% | 81.96% |
| test | 2500 | 78.00% | 77.19% | 72.91% | 81.48% |
