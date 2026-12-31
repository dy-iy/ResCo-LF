# v1 / simple_vote / TF-IDF + LR

训练 286/8526 条，移除弃权 8240 条。训练类别分布为 negative 215，positive 71。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 50.70% | 35.27% | 66.88% | 3.67% |
| test | 1066 | 50.84% | 35.18% | 67.04% | 3.32% |
