# v5 / simple_vote / TF-IDF + LR

训练 721/1823 条；移除弃权 1102 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 69.62% | 67.45% | 75.84% | 59.07% |
| test | 521 | 71.40% | 69.31% | 77.32% | 61.30% |
