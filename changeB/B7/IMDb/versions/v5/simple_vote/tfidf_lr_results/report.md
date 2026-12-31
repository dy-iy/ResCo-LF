# v5 / simple_vote / TF-IDF + LR

训练 12863/20000 条；移除弃权 7137 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 86.76% | 86.71% | 85.91% | 87.51% |
| test | 2500 | 85.96% | 85.89% | 84.86% | 86.91% |
