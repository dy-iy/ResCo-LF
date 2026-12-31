# v5 / simple_vote / TF-IDF + LR

训练 18795/30400 条；移除弃权 11605 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.21% | 87.06% | 85.66% | 88.46% |
| test | 3800 | 88.74% | 88.54% | 87.05% | 90.03% |
