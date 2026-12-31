# v5 / simple_vote / TF-IDF + LR

训练 2981/14000 条；移除弃权 11019 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 75.10% | 66.93% | 83.37% | 50.50% |
| test | 4000 | 74.30% | 66.50% | 82.66% | 50.34% |
