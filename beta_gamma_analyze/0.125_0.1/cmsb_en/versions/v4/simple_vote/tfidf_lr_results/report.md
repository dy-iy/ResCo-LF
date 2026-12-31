# v4 / simple_vote / TF-IDF + LR

训练 649/1823 条；移除弃权 1174 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 67.31% | 63.98% | 74.93% | 53.04% |
| test | 521 | 68.52% | 65.47% | 75.74% | 55.19% |
