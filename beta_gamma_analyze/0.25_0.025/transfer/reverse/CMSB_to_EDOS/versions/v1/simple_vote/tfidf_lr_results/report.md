# v1 / simple_vote / TF-IDF + LR

训练 1337/14000 条，移除弃权 12663 条。训练类别分布为 not sexist 927，sexist 410。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 70.10% | 62.42% | 79.41% | 45.44% |
| test | 4000 | 70.60% | 62.40% | 79.96% | 44.84% |
