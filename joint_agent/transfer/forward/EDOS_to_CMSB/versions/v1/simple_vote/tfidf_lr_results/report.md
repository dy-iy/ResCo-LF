# v1 / simple_vote / TF-IDF + LR

训练 1250/1823 条，移除弃权 573 条。训练类别分布为 non-sexist 1216，sexist 34。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 53.46% | 35.57% | 69.52% | 1.63% |
| test | 521 | 53.36% | 35.16% | 69.51% | 0.82% |
