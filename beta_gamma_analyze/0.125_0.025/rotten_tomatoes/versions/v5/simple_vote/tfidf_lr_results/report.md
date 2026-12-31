# v5 / simple_vote / TF-IDF + LR

训练 3395/8526 条；移除弃权 5131 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 62.35% | 58.35% | 45.44% | 71.25% |
| test | 1066 | 64.73% | 61.69% | 50.91% | 72.47% |
