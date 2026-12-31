# v5 / simple_vote / TF-IDF + LR

训练 18857/30400 条；移除弃权 11543 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 80.53% | 79.81% | 76.01% | 83.61% |
| test | 3800 | 81.05% | 80.13% | 75.84% | 84.42% |
