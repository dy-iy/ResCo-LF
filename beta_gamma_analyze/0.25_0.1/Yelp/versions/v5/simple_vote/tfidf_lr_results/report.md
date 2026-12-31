# v5 / simple_vote / TF-IDF + LR

训练 23558/30400 条；移除弃权 6842 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 88.24% | 88.14% | 87.08% | 89.20% |
| test | 3800 | 90.16% | 90.02% | 88.85% | 91.19% |
