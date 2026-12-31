# v5 / simple_vote / TF-IDF + LR

训练 4264/14000 条；移除弃权 9736 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 80.95% | 68.04% | 88.35% | 47.74% |
| test | 4000 | 79.97% | 66.36% | 87.76% | 44.95% |
