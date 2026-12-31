# v5 / Snorkel / TF-IDF + LR

训练 11282/12815 条；移除弃权 1533 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 92.84% | 85.39% | 74.95% | 95.82% |
| test | 3662 | 93.09% | 85.90% | 75.84% | 95.97% |
