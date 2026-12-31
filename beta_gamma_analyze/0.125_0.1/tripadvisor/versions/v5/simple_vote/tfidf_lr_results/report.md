# v5 / simple_vote / TF-IDF + LR

训练 10532/12815 条；移除弃权 2283 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 95.46% | 91.76% | 86.24% | 97.28% |
| test | 3662 | 95.96% | 92.76% | 87.95% | 97.57% |
