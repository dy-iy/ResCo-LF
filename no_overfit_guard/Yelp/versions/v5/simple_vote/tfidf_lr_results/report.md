# v5 / simple_vote / TF-IDF + LR

训练 23135/30400 条；移除弃权 7265 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 90.13% | 90.12% | 89.71% | 90.52% |
| test | 3800 | 92.16% | 92.12% | 91.54% | 92.69% |
