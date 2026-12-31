# v5 / simple_vote / TF-IDF + LR

训练 10798/12815 条；移除弃权 2017 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 94.70% | 90.57% | 84.33% | 96.81% |
| test | 3662 | 95.41% | 91.89% | 86.54% | 97.24% |
