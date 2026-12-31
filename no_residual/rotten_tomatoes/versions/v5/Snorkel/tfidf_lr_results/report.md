# v5 / Snorkel / TF-IDF + LR

训练 3371/8526 条；移除弃权 5155 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 65.63% | 64.44% | 57.93% | 70.95% |
| test | 1066 | 68.01% | 66.93% | 60.94% | 72.92% |
