# v1 / simple_vote / TF-IDF + LR

训练 206/1823 条，移除弃权 1617 条。训练类别分布为 non-sexist 151，sexist 55。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 56.15% | 43.24% | 70.31% | 16.18% |
| test | 521 | 55.85% | 42.51% | 70.21% | 14.81% |
