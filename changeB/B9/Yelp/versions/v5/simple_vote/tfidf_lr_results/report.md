# v5 / simple_vote / TF-IDF + LR

训练 18867/30400 条；移除弃权 11533 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 85.66% | 85.37% | 83.30% | 87.43% |
| test | 3800 | 86.92% | 86.57% | 84.40% | 88.74% |
