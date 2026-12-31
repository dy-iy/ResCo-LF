# v1 / Snorkel / TF-IDF + LR

训练 1260/1823 条，移除弃权 563 条。训练类别分布为 non-sexist 1217，sexist 43。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 53.85% | 36.46% | 69.70% | 3.23% |
| test | 521 | 53.36% | 35.16% | 69.51% | 0.82% |
