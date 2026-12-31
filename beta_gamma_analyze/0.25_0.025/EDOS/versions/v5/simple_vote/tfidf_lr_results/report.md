# v5 / simple_vote / TF-IDF + LR

训练 3940/14000 条；移除弃权 10060 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 77.40% | 51.77% | 86.93% | 16.61% |
| test | 4000 | 77.62% | 52.28% | 87.06% | 17.51% |
