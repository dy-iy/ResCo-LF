# v5 / simple_vote / TF-IDF + LR

训练 3160/4571 条；ham 2624，spam 536；移除弃权 1411 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 98.20% | 95.83% | 96.61% | 89.06% | 92.68% |
| test | 500 | 98.40% | 96.42% | 98.36% | 89.55% | 93.75% |
