# v5 / Snorkel / TF-IDF + LR

训练 700/1823 条；移除弃权 1123 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 61.54% | 61.50% | 62.69% | 60.32% |
| test | 521 | 63.15% | 62.98% | 65.47% | 60.49% |
