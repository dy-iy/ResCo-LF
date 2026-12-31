# v5 / Snorkel / TF-IDF + LR

训练 11430/12815 条；移除弃权 1385 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 94.26% | 88.78% | 80.94% | 96.62% |
| test | 3662 | 94.37% | 89.10% | 81.51% | 96.68% |
