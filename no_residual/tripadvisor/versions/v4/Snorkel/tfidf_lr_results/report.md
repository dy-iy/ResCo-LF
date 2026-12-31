# v4 / Snorkel / TF-IDF + LR

训练 10949/12815 条；移除弃权 1866 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 93.61% | 87.11% | 77.97% | 96.26% |
| test | 3662 | 93.94% | 87.89% | 79.33% | 96.45% |
