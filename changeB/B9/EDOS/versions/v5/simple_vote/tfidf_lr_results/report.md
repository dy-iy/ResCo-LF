# v5 / simple_vote / TF-IDF + LR

训练 4134/14000 条；移除弃权 9866 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 80.45% | 63.21% | 88.39% | 38.03% |
| test | 4000 | 79.95% | 62.32% | 88.09% | 36.55% |
