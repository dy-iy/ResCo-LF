# v5 / simple_vote / TF-IDF + LR

训练 14324/20000 条；移除弃权 5676 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.48% | 85.38% | 84.16% | 86.60% |
| test | 2500 | 85.56% | 85.45% | 84.19% | 86.71% |
