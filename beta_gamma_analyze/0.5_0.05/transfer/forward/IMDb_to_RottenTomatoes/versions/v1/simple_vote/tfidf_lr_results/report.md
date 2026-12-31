# v1 / simple_vote / TF-IDF + LR

训练 685/8526 条，移除弃权 7841 条。训练类别分布为 negative 381，positive 304。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 63.10% | 62.57% | 67.00% | 58.15% |
| test | 1066 | 64.73% | 64.28% | 68.30% | 60.25% |
