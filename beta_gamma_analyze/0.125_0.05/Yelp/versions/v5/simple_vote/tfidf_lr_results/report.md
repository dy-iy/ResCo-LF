# v5 / simple_vote / TF-IDF + LR

训练 21781/30400 条；移除弃权 8619 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 88.18% | 88.09% | 87.01% | 89.16% |
| test | 3800 | 89.24% | 89.08% | 87.77% | 90.39% |
