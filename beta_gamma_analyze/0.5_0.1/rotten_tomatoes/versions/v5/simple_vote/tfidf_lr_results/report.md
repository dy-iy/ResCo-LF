# v5 / simple_vote / TF-IDF + LR

训练 3687/8526 条；移除弃权 4839 条。

word (1, 2) gram；验证集 positive F1 选 C=0.1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 64.88% | 63.95% | 58.17% | 69.74% |
| test | 1066 | 65.10% | 64.40% | 59.39% | 69.41% |
