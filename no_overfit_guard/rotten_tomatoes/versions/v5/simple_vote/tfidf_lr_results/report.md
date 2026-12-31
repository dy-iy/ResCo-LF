# v5 / simple_vote / TF-IDF + LR

训练 3814/8526 条；移除弃权 4712 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 70.70% | 70.48% | 67.90% | 73.06% |
| test | 1066 | 70.64% | 70.39% | 67.70% | 73.09% |
