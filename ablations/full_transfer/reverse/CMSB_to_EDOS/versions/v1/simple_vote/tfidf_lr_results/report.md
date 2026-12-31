# v1 / simple_vote / TF-IDF + LR

训练 705/14000 条，移除弃权 13295 条。训练类别分布为 not sexist 420，sexist 285。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 68.85% | 56.33% | 79.71% | 32.94% |
| test | 4000 | 69.75% | 58.09% | 80.20% | 35.98% |
