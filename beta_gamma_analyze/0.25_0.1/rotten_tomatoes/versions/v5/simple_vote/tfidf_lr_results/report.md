# v5 / simple_vote / TF-IDF + LR

训练 3535/8526 条；移除弃权 4991 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 61.31% | 56.66% | 42.46% | 70.86% |
| test | 1066 | 63.79% | 59.58% | 46.54% | 72.62% |
