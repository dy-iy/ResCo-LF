# v5 / Snorkel / TF-IDF + LR

训练 13548/20000 条；移除弃权 6452 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 82.56% | 82.25% | 79.89% | 84.60% |
| test | 2500 | 81.76% | 81.39% | 78.77% | 84.01% |
