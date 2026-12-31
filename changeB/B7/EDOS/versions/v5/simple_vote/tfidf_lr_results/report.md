# v5 / simple_vote / TF-IDF + LR

训练 5435/14000 条；移除弃权 8565 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 81.55% | 66.32% | 88.97% | 43.66% |
| test | 4000 | 81.60% | 66.77% | 88.97% | 44.58% |
