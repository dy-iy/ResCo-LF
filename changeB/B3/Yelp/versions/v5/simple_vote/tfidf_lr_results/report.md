# v5 / simple_vote / TF-IDF + LR

训练 19051/30400 条；移除弃权 11349 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 88.34% | 88.28% | 87.39% | 89.16% |
| test | 3800 | 90.08% | 89.98% | 88.99% | 90.97% |
