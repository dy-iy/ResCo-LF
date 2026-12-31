# v5 / simple_vote / TF-IDF + LR

训练 1130/1823 条；移除弃权 693 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 71.54% | 71.20% | 74.31% | 68.10% |
| test | 521 | 75.43% | 75.07% | 78.08% | 72.05% |
