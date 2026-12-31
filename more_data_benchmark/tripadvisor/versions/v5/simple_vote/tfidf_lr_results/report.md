# v5 / simple_vote / TF-IDF + LR

训练 11159/12815 条；移除弃权 1656 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 95.14% | 91.04% | 84.99% | 97.10% |
| test | 3662 | 95.55% | 91.86% | 86.38% | 97.34% |
