# v5 / simple_vote / TF-IDF + LR

训练 769/1823 条；移除弃权 1054 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 71.54% | 70.85% | 75.33% | 66.36% |
| test | 521 | 72.17% | 71.19% | 76.50% | 65.88% |
