# v5 / simple_vote / TF-IDF + LR

训练 13953/20000 条；移除弃权 6047 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 83.00% | 82.69% | 80.37% | 85.01% |
| test | 2500 | 81.20% | 80.72% | 77.68% | 83.76% |
