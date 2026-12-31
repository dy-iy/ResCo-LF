# v1 / simple_vote / TF-IDF + LR

训练 640/14000 条，移除弃权 13360 条。训练类别分布为 not sexist 241，sexist 399。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 31.90% | 30.62% | 21.18% | 40.05% |
| test | 4000 | 32.82% | 31.69% | 22.90% | 40.49% |
