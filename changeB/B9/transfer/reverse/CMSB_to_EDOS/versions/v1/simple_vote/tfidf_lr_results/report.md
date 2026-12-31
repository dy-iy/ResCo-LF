# v1 / simple_vote / TF-IDF + LR

训练 693/14000 条，移除弃权 13307 条。训练类别分布为 not sexist 428，sexist 265。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 71.20% | 60.41% | 81.08% | 39.75% |
| test | 4000 | 71.38% | 60.09% | 81.31% | 38.87% |
