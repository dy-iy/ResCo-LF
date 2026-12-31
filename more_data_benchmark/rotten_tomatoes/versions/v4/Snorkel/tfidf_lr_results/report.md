# v4 / Snorkel / TF-IDF + LR

训练 3227/8526 条；移除弃权 5299 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 64.79% | 62.74% | 53.99% | 71.48% |
| test | 1066 | 66.70% | 65.03% | 57.38% | 72.67% |
