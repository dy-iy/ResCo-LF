# v5 / simple_vote / TF-IDF + LR

训练 22283/30400 条；移除弃权 8117 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 86.95% | 86.80% | 85.41% | 88.19% |
| test | 3800 | 88.89% | 88.71% | 87.24% | 90.17% |
