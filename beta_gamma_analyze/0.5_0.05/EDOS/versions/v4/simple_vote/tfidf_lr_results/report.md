# v4 / simple_vote / TF-IDF + LR

训练 4431/14000 条；移除弃权 9569 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 78.15% | 55.10% | 87.27% | 22.93% |
| test | 4000 | 77.55% | 53.45% | 86.94% | 19.96% |
