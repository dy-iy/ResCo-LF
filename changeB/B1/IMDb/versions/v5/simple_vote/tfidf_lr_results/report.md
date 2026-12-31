# v5 / simple_vote / TF-IDF + LR

训练 10837/20000 条；移除弃权 9163 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.72% | 85.64% | 84.61% | 86.68% |
| test | 2500 | 84.52% | 84.43% | 83.21% | 85.64% |
