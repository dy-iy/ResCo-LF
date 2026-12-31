# v5 / simple_vote / TF-IDF + LR

训练 604/1823 条；移除弃权 1219 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 68.85% | 67.03% | 74.77% | 59.30% |
| test | 521 | 70.44% | 68.51% | 76.31% | 60.71% |
