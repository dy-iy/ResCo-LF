# v5 / simple_vote / TF-IDF + LR

训练 3131/8526 条；移除弃权 5395 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 62.25% | 59.02% | 47.52% | 70.53% |
| test | 1066 | 66.70% | 64.57% | 55.90% | 73.25% |
