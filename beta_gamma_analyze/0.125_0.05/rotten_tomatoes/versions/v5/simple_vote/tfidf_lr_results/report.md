# v5 / simple_vote / TF-IDF + LR

训练 3209/8526 条；移除弃权 5317 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 62.44% | 58.53% | 45.80% | 71.26% |
| test | 1066 | 63.79% | 60.44% | 48.94% | 71.95% |
