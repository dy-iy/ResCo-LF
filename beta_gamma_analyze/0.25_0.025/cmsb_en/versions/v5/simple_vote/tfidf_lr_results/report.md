# v5 / simple_vote / TF-IDF + LR

训练 864/1823 条；移除弃权 959 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 68.46% | 64.98% | 76.02% | 53.93% |
| test | 521 | 66.79% | 62.52% | 75.18% | 49.86% |
