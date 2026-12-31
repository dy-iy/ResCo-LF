# v1 / simple_vote / TF-IDF + LR

训练 1049/8526 条，移除弃权 7477 条。训练类别分布为 negative 185，positive 864。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 51.74% | 37.30% | 7.22% | 67.39% |
| test | 1066 | 51.69% | 37.13% | 6.87% | 67.38% |
