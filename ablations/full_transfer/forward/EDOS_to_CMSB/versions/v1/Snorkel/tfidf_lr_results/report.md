# v1 / Snorkel / TF-IDF + LR

训练 461/1823 条，移除弃权 1362 条。训练类别分布为 non-sexist 389，sexist 72。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 52.31% | 35.06% | 68.53% | 1.59% |
| test | 521 | 52.02% | 34.57% | 68.35% | 0.79% |
