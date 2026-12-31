# v5 / simple_vote / TF-IDF + LR

训练 693/1823 条；移除弃权 1130 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 66.15% | 62.21% | 74.42% | 50.00% |
| test | 521 | 68.52% | 64.82% | 76.23% | 53.41% |
