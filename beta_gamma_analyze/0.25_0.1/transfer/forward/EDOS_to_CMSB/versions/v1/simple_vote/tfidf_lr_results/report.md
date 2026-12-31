# v1 / simple_vote / TF-IDF + LR

训练 332/1823 条，移除弃权 1491 条。训练类别分布为 non-sexist 291，sexist 41。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 53.46% | 36.28% | 69.37% | 3.20% |
| test | 521 | 53.36% | 35.53% | 69.43% | 1.62% |
