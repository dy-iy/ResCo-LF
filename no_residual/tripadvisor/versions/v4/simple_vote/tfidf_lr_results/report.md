# v4 / simple_vote / TF-IDF + LR

训练 10451/12815 条；移除弃权 2364 条。

word (1, 2) gram；验证集 positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 94.59% | 89.46% | 82.10% | 96.81% |
| test | 3662 | 94.87% | 90.12% | 83.27% | 96.97% |
