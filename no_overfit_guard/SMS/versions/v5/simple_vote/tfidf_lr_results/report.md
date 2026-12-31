# v5 / simple_vote / TF-IDF + LR

训练 3441/4571 条；ham 2918，spam 523；移除弃权 1130 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.80% | 94.90% | 94.92% | 87.50% | 91.06% |
| test | 500 | 98.80% | 97.31% | 100.00% | 91.04% | 95.31% |
