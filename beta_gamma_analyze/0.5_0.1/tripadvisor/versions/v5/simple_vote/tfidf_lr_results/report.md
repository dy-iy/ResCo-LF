# v5 / simple_vote / TF-IDF + LR

训练 10343/12815 条；移除弃权 2472 条。

word (1, 2) gram；验证集 positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 94.70% | 90.10% | 83.36% | 96.85% |
| test | 3662 | 95.17% | 91.26% | 85.41% | 97.10% |
