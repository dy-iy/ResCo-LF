# v5 / simple_vote / TF-IDF + LR

训练 671/1823 条；移除弃权 1152 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 72.31% | 70.75% | 77.50% | 64.00% |
| test | 521 | 69.87% | 67.80% | 75.96% | 59.64% |
