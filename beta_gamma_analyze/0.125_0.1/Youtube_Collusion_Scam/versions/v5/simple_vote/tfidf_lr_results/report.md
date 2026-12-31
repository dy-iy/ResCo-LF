# v5 / simple_vote / TF-IDF + LR

训练 769/1256 条；移除弃权 487 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=0.1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 98.70% | 98.68% | 98.86% | 98.50% |
| test | 639 | 98.44% | 98.41% | 98.60% | 98.22% |
