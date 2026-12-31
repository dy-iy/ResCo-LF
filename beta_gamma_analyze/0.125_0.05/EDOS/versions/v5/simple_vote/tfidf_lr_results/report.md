# v5 / simple_vote / TF-IDF + LR

训练 4427/14000 条；移除弃权 9573 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 80.15% | 63.49% | 88.15% | 38.83% |
| test | 4000 | 79.85% | 61.69% | 88.07% | 35.31% |
