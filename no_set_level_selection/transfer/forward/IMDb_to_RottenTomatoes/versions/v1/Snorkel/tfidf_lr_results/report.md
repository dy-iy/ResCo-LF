# v1 / Snorkel / TF-IDF + LR

训练 162/8526 条，移除弃权 8364 条。训练类别分布为 negative 57，positive 105。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 53.71% | 43.65% | 19.84% | 67.46% |
| test | 1066 | 52.91% | 42.02% | 16.89% | 67.15% |
