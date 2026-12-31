# v5 / simple_vote / TF-IDF + LR

训练 21533/30400 条；移除弃权 8867 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.71% | 89.66% | 88.93% | 90.39% |
| test | 3800 | 90.76% | 90.67% | 89.73% | 91.61% |
