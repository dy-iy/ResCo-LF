# v5 / simple_vote / TF-IDF + LR

训练 3126/8526 条；移除弃权 5400 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 61.60% | 56.52% | 41.65% | 71.38% |
| test | 1066 | 61.16% | 56.53% | 42.34% | 70.72% |
