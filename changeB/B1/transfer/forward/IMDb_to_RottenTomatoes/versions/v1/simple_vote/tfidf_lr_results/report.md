# v1 / simple_vote / TF-IDF + LR

训练 178/8526 条，移除弃权 8348 条。训练类别分布为 negative 138，positive 40。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 50.61% | 35.07% | 66.83% | 3.31% |
| test | 1066 | 50.94% | 35.38% | 67.09% | 3.68% |
