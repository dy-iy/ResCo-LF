# v5 / Snorkel / TF-IDF + LR

训练 848/1823 条；移除弃权 975 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 64.62% | 63.02% | 70.70% | 55.34% |
| test | 521 | 62.19% | 60.42% | 68.78% | 52.07% |
