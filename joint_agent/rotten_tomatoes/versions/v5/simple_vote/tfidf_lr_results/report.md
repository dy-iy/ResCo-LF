# v5 / simple_vote / TF-IDF + LR

训练 3845/8526 条；移除弃权 4681 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 65.73% | 63.34% | 53.97% | 72.70% |
| test | 1066 | 68.39% | 66.59% | 58.85% | 74.33% |
