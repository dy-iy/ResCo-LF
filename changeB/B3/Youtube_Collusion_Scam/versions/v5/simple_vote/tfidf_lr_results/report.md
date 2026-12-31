# v5 / simple_vote / TF-IDF + LR

训练 848/1256 条；移除弃权 408 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 98.38% | 98.34% | 98.58% | 98.11% |
| test | 639 | 97.18% | 97.13% | 97.53% | 96.73% |
