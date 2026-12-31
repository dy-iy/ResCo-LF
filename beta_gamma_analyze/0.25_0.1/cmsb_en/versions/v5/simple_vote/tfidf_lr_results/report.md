# v5 / simple_vote / TF-IDF + LR

训练 630/1823 条；移除弃权 1193 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 67.31% | 64.51% | 74.47% | 54.55% |
| test | 521 | 68.33% | 65.30% | 75.56% | 55.04% |
