# v1 / simple_vote / TF-IDF + LR

训练 1491/14000 条，移除弃权 12509 条。训练类别分布为 not sexist 1121，sexist 370。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 74.00% | 58.10% | 83.91% | 32.29% |
| test | 4000 | 73.00% | 56.87% | 83.25% | 30.50% |
