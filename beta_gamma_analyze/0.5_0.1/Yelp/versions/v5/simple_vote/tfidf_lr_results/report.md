# v5 / simple_vote / TF-IDF + LR

训练 21957/30400 条；移除弃权 8443 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 88.55% | 88.45% | 87.37% | 89.54% |
| test | 3800 | 90.11% | 89.95% | 88.72% | 91.19% |
