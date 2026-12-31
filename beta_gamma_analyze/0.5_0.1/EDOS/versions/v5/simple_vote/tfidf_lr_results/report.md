# v5 / simple_vote / TF-IDF + LR

训练 3065/14000 条；移除弃权 10935 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 80.35% | 65.62% | 88.12% | 43.13% |
| test | 4000 | 79.57% | 65.04% | 87.58% | 42.51% |
