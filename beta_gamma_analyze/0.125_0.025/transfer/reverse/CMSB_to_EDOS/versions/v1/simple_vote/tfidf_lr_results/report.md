# v1 / simple_vote / TF-IDF + LR

训练 1147/14000 条，移除弃权 12853 条。训练类别分布为 not sexist 485，sexist 662。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 51.15% | 50.28% | 56.87% | 43.69% |
| test | 4000 | 49.50% | 48.77% | 54.89% | 42.65% |
