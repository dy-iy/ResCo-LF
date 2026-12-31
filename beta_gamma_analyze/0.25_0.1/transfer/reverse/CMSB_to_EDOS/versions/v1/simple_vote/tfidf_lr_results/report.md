# v1 / simple_vote / TF-IDF + LR

训练 490/14000 条，移除弃权 13510 条。训练类别分布为 not sexist 190，sexist 300。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 33.00% | 31.92% | 23.34% | 40.50% |
| test | 4000 | 32.67% | 31.72% | 23.65% | 39.79% |
