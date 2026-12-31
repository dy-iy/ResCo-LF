# v5 / simple_vote / TF-IDF + LR

训练 3255/4571 条；ham 2728，spam 527；移除弃权 1316 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.40% | 93.97% | 93.22% | 85.94% | 89.43% |
| test | 500 | 98.60% | 96.84% | 100.00% | 89.55% | 94.49% |
