# v5 / simple_vote / TF-IDF + LR

训练 808/1256 条；移除弃权 448 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 98.05% | 98.01% | 98.30% | 97.73% |
| test | 639 | 96.40% | 96.32% | 96.86% | 95.78% |
