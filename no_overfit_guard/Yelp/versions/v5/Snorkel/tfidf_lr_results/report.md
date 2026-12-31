# v5 / Snorkel / TF-IDF + LR

训练 24012/30400 条；移除弃权 6388 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 90.29% | 90.28% | 89.98% | 90.58% |
| test | 3800 | 92.42% | 92.39% | 91.89% | 92.89% |
