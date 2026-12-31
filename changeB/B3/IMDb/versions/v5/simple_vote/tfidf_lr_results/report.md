# v5 / simple_vote / TF-IDF + LR

训练 14468/20000 条；移除弃权 5532 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 84.88% | 84.75% | 83.35% | 86.15% |
| test | 2500 | 83.68% | 83.48% | 81.67% | 85.29% |
