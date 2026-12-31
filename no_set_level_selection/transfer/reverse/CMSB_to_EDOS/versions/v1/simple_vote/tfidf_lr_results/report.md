# v1 / simple_vote / TF-IDF + LR

训练 798/14000 条，移除弃权 13202 条。训练类别分布为 not sexist 273，sexist 525。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 37.65% | 37.53% | 34.81% | 40.25% |
| test | 4000 | 37.40% | 37.22% | 33.86% | 40.58% |
