# v5 / simple_vote / TF-IDF + LR

训练 13340/20000 条；移除弃权 6660 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.76% | 85.69% | 84.66% | 86.72% |
| test | 2500 | 85.00% | 84.89% | 83.59% | 86.19% |
