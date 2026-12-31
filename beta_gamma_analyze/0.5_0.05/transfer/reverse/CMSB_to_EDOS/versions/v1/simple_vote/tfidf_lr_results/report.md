# v1 / simple_vote / TF-IDF + LR

训练 761/14000 条，移除弃权 13239 条。训练类别分布为 not sexist 368，sexist 393。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 45.00% | 44.80% | 48.11% | 41.49% |
| test | 4000 | 44.52% | 44.30% | 47.85% | 40.75% |
