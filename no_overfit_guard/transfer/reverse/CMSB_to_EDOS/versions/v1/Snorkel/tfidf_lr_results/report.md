# v1 / Snorkel / TF-IDF + LR

训练 1587/14000 条，移除弃权 12413 条。训练类别分布为 not sexist 1539，sexist 48。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 75.85% | 43.74% | 86.24% | 1.23% |
| test | 4000 | 75.80% | 43.32% | 86.23% | 0.41% |
