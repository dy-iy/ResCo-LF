# v5 / simple_vote / TF-IDF + LR

训练 14223/20000 条；移除弃权 5777 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 84.04% | 83.85% | 82.08% | 85.61% |
| test | 2500 | 82.88% | 82.61% | 80.42% | 84.79% |
