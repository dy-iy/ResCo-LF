# v1 / simple_vote / TF-IDF + LR

训练 11042/12815 条，移除弃权 1773 条。训练类别分布为 negative 1466，positive 9576。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 90.93% | 81.69% | 68.68% | 94.70% |
| test | 3662 | 91.43% | 83.03% | 71.09% | 94.97% |
