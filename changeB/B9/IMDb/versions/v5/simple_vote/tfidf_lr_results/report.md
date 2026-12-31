# v5 / simple_vote / TF-IDF + LR

训练 14875/20000 条；移除弃权 5125 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 83.44% | 83.18% | 81.10% | 85.27% |
| test | 2500 | 82.32% | 82.00% | 79.61% | 84.39% |
