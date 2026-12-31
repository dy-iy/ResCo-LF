# v5 / simple_vote / TF-IDF + LR

训练 3254/14000 条；移除弃权 10746 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 78.00% | 63.82% | 86.47% | 41.18% |
| test | 4000 | 77.10% | 62.38% | 85.91% | 38.85% |
