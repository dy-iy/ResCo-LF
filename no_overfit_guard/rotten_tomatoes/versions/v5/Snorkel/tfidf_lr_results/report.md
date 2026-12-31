# v5 / Snorkel / TF-IDF + LR

训练 3926/8526 条；移除弃权 4600 条。

word (1, 2) gram；验证集 positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 70.52% | 70.25% | 67.43% | 73.07% |
| test | 1066 | 71.76% | 71.54% | 69.00% | 74.07% |
