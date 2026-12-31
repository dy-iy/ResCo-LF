# v5 / simple_vote / TF-IDF + LR

训练 2855/4571 条；ham 2357，spam 498；移除弃权 1716 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.80% | 94.97% | 93.44% | 89.06% | 91.20% |
| test | 500 | 98.20% | 95.94% | 98.33% | 88.06% | 92.91% |
