# v5 / simple_vote / TF-IDF + LR

训练 13204/20000 条；移除弃权 6796 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 82.20% | 81.82% | 79.20% | 84.45% |
| test | 2500 | 80.84% | 80.34% | 77.20% | 83.48% |
