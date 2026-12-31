# v5 / simple_vote / TF-IDF + LR

训练 10725/12815 条；移除弃权 2090 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 95.03% | 90.94% | 84.86% | 97.03% |
| test | 3662 | 95.52% | 91.98% | 86.64% | 97.31% |
