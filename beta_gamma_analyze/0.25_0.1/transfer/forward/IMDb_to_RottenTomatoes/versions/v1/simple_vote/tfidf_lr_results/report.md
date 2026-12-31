# v1 / simple_vote / TF-IDF + LR

训练 491/8526 条，移除弃权 8035 条。训练类别分布为 negative 216，positive 275。

使用词级 1–2 gram，按验证集 positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 55.40% | 46.71% | 25.20% | 68.23% |
| test | 1066 | 56.57% | 48.27% | 27.54% | 68.99% |
