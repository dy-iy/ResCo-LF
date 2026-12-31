# v5 / Snorkel / TF-IDF + LR

训练 3969/8526 条；移除弃权 4557 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 68.08% | 66.69% | 59.91% | 73.48% |
| test | 1066 | 68.76% | 67.66% | 61.68% | 73.63% |
