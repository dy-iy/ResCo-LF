# v1 / simple_vote / TF-IDF + LR

训练 2331/14000 条，移除弃权 11669 条。训练类别分布为 not sexist 1834，sexist 497。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 61.30% | 57.27% | 70.39% | 44.16% |
| test | 4000 | 60.68% | 56.85% | 69.70% | 44.00% |
