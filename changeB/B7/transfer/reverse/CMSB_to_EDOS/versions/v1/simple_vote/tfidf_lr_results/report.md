# v1 / simple_vote / TF-IDF + LR

训练 553/14000 条，移除弃权 13447 条。训练类别分布为 not sexist 272，sexist 281。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 48.80% | 48.04% | 54.33% | 41.75% |
| test | 4000 | 48.15% | 47.29% | 54.03% | 40.54% |
