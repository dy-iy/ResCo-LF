# v5 / simple_vote / TF-IDF + LR

训练 2494/14000 条；移除弃权 11506 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 75.35% | 59.84% | 84.80% | 34.87% |
| test | 4000 | 76.12% | 59.84% | 85.41% | 34.27% |
