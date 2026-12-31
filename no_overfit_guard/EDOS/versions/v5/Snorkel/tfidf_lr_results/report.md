# v5 / Snorkel / TF-IDF + LR

训练 2524/14000 条；移除弃权 11476 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 75.90% | 43.95% | 86.27% | 1.63% |
| test | 4000 | 75.98% | 44.08% | 86.31% | 1.84% |
