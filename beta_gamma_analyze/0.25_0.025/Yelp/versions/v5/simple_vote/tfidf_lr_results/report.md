# v5 / simple_vote / TF-IDF + LR

训练 20668/30400 条；移除弃权 9732 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 85.24% | 84.93% | 82.79% | 87.08% |
| test | 3800 | 85.92% | 85.53% | 83.14% | 87.92% |
