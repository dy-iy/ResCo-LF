# v1 / simple_vote / TF-IDF + LR

训练 286/8526 条，移除弃权 8240 条。训练类别分布为 negative 144，positive 142。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 60.38% | 60.28% | 62.25% | 58.30% |
| test | 1066 | 60.69% | 60.58% | 62.69% | 58.47% |
