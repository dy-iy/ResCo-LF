# v5 / simple_vote / TF-IDF + LR

训练 674/1823 条；移除弃权 1149 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 66.54% | 62.74% | 74.64% | 50.85% |
| test | 521 | 67.37% | 63.93% | 75.07% | 52.78% |
