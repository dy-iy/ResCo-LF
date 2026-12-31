# v5 / simple_vote / TF-IDF + LR

训练 22774/30400 条；移除弃权 7626 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.13% | 89.09% | 88.45% | 89.73% |
| test | 3800 | 90.89% | 90.82% | 90.01% | 91.63% |
