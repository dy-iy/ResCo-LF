# v5 / simple_vote / TF-IDF + LR

训练 825/1256 条；移除弃权 431 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 95.45% | 95.32% | 96.11% | 94.53% |
| test | 639 | 93.74% | 93.55% | 94.67% | 92.42% |
