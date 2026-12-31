# v5 / simple_vote / TF-IDF + LR

训练 14885/20000 条；移除弃权 5115 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 87.56% | 87.54% | 87.00% | 88.07% |
| test | 2500 | 86.00% | 85.95% | 85.13% | 86.77% |
