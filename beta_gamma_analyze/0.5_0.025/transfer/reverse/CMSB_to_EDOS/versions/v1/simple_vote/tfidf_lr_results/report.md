# v1 / simple_vote / TF-IDF + LR

训练 508/14000 条，移除弃权 13492 条。训练类别分布为 not sexist 164，sexist 344。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 27.60% | 24.71% | 9.95% | 39.46% |
| test | 4000 | 27.25% | 24.19% | 8.95% | 39.43% |
