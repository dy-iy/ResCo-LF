# v1 / Snorkel / TF-IDF + LR

训练 1049/1823 条，移除弃权 774 条。训练类别分布为 non-sexist 566，sexist 483。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 58.85% | 58.46% | 54.47% | 62.46% |
| test | 521 | 61.04% | 60.73% | 57.26% | 64.20% |
