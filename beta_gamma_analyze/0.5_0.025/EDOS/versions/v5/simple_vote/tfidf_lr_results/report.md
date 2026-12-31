# v5 / simple_vote / TF-IDF + LR

训练 5566/14000 条；移除弃权 8434 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 77.00% | 48.82% | 86.80% | 10.85% |
| test | 4000 | 76.88% | 48.76% | 86.72% | 10.80% |
