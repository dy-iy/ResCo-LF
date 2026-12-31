# v1 / simple_vote / TF-IDF + LR

训练 8900/14000 条，移除弃权 5100 条。训练类别分布为 not sexist 6901，sexist 1999。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 68.65% | 62.52% | 77.68% | 47.36% |
| test | 4000 | 67.27% | 61.34% | 76.49% | 46.20% |
