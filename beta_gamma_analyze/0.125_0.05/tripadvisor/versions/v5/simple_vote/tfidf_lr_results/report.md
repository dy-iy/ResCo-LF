# v5 / simple_vote / TF-IDF + LR

训练 10559/12815 条；移除弃权 2256 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 95.19% | 91.28% | 85.43% | 97.12% |
| test | 3662 | 96.20% | 93.17% | 88.62% | 97.72% |
