# v5 / simple_vote / TF-IDF + LR

训练 3227/4571 条；ham 2714，spam 513；移除弃权 1344 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.60% | 94.48% | 93.33% | 87.50% | 90.32% |
| test | 500 | 98.60% | 96.84% | 100.00% | 89.55% | 94.49% |
