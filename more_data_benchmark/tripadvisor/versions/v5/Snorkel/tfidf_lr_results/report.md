# v5 / Snorkel / TF-IDF + LR

训练 11571/12815 条；移除弃权 1244 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 94.21% | 88.66% | 80.73% | 96.59% |
| test | 3662 | 94.81% | 89.94% | 82.94% | 96.94% |
