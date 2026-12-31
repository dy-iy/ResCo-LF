# v5 / simple_vote / TF-IDF + LR

训练 4713/8526 条；移除弃权 3813 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 61.41% | 56.18% | 41.03% | 71.32% |
| test | 1066 | 60.98% | 55.50% | 39.88% | 71.11% |
