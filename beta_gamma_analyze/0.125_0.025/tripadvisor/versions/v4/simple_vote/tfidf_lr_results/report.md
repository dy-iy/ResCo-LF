# v4 / simple_vote / TF-IDF + LR

训练 10632/12815 条；移除弃权 2183 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 94.54% | 89.73% | 82.70% | 96.76% |
| test | 3662 | 95.58% | 91.86% | 86.36% | 97.36% |
