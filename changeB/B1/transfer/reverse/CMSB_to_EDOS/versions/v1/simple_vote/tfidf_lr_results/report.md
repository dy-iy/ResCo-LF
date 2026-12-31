# v1 / simple_vote / TF-IDF + LR

训练 256/14000 条，移除弃权 13744 条。训练类别分布为 not sexist 159，sexist 97。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 62.35% | 51.29% | 74.50% | 28.08% |
| test | 4000 | 62.98% | 52.55% | 74.79% | 30.31% |
