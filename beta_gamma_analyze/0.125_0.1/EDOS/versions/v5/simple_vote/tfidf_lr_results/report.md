# v5 / simple_vote / TF-IDF + LR

训练 2605/14000 条；移除弃权 11395 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 74.55% | 65.53% | 83.16% | 47.90% |
| test | 4000 | 72.95% | 63.74% | 82.01% | 45.46% |
