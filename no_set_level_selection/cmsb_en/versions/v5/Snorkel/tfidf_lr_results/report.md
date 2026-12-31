# v5 / Snorkel / TF-IDF + LR

训练 786/1823 条；移除弃权 1037 条。

word (1, 2) gram；验证集 sexist F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 64.62% | 64.26% | 60.68% | 67.83% |
| test | 521 | 63.92% | 63.79% | 61.63% | 65.94% |
