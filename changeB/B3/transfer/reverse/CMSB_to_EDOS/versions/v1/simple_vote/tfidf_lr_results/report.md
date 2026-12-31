# v1 / simple_vote / TF-IDF + LR

训练 1221/14000 条，移除弃权 12779 条。训练类别分布为 not sexist 924，sexist 297。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 75.40% | 52.42% | 85.49% | 19.34% |
| test | 4000 | 76.30% | 53.97% | 86.03% | 21.91% |
