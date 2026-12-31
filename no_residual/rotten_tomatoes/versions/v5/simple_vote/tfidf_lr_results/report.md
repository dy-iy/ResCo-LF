# v5 / simple_vote / TF-IDF + LR

训练 3284/8526 条；移除弃权 5242 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 66.76% | 65.86% | 60.31% | 71.41% |
| test | 1066 | 68.29% | 67.52% | 62.53% | 72.52% |
