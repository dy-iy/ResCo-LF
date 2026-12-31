# v5 / simple_vote / TF-IDF + LR

训练 3649/8526 条；移除弃权 4877 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 63.85% | 61.37% | 51.57% | 71.16% |
| test | 1066 | 67.82% | 65.87% | 57.71% | 74.03% |
