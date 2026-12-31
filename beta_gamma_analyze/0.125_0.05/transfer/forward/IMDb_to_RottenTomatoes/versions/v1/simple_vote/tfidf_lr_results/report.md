# v1 / simple_vote / TF-IDF + LR

训练 229/8526 条，移除弃权 8297 条。训练类别分布为 negative 130，positive 99。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 53.80% | 45.90% | 66.58% | 25.23% |
| test | 1066 | 51.97% | 44.81% | 64.69% | 24.93% |
