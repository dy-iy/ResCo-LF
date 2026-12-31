# v5 / simple_vote / TF-IDF + LR

训练 3179/8526 条；移除弃权 5347 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 64.32% | 61.61% | 51.41% | 71.81% |
| test | 1066 | 65.01% | 62.48% | 52.72% | 72.23% |
