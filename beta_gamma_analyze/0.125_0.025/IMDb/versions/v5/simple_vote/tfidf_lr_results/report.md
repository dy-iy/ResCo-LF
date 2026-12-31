# v5 / simple_vote / TF-IDF + LR

训练 13251/20000 条；移除弃权 6749 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.68% | 85.56% | 84.24% | 86.88% |
| test | 2500 | 84.80% | 84.64% | 83.05% | 86.22% |
