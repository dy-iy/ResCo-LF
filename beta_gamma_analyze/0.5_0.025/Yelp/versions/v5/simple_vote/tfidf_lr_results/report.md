# v5 / simple_vote / TF-IDF + LR

训练 20879/30400 条；移除弃权 9521 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 88.00% | 87.87% | 86.63% | 89.12% |
| test | 3800 | 89.21% | 89.04% | 87.69% | 90.40% |
