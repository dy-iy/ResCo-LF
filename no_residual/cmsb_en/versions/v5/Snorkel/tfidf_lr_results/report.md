# v5 / Snorkel / TF-IDF + LR

训练 1163/1823 条；移除弃权 660 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 72.31% | 72.07% | 74.65% | 69.49% |
| test | 521 | 75.82% | 75.54% | 78.12% | 72.96% |
