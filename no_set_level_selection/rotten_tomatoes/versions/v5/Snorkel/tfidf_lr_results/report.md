# v5 / Snorkel / TF-IDF + LR

训练 3258/8526 条；移除弃权 5268 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 63.10% | 59.33% | 46.96% | 71.71% |
| test | 1066 | 63.23% | 59.63% | 47.59% | 71.68% |
