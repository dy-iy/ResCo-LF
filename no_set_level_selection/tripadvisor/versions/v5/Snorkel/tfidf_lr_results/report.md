# v5 / Snorkel / TF-IDF + LR

训练 10853/12815 条；移除弃权 1962 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 95.08% | 91.08% | 85.10% | 97.05% |
| test | 3662 | 96.01% | 92.76% | 87.91% | 97.61% |
