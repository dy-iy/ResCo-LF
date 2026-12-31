# v5 / simple_vote / TF-IDF + LR

训练 10837/12815 条；移除弃权 1978 条。

word (1, 2) gram；验证集 positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 94.64% | 89.90% | 82.99% | 96.82% |
| test | 3662 | 95.47% | 91.58% | 85.86% | 97.30% |
