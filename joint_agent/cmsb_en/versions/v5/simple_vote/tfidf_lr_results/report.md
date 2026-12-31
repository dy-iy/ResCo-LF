# v5 / simple_vote / TF-IDF + LR

训练 840/1823 条；移除弃权 983 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 65.38% | 60.67% | 74.29% | 47.06% |
| test | 521 | 64.88% | 59.08% | 74.48% | 43.69% |
