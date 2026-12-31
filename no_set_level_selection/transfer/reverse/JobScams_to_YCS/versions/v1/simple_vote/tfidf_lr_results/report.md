# v1 / simple_vote / TF-IDF + LR

训练 83/1256 条，移除弃权 1173 条。训练类别分布为 no collusion scam 56，collusion scam 27。

使用词级 1–2 gram，按验证集 collusion scam F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 59.09% | 42.90% | 73.31% | 12.50% |
| test | 639 | 57.12% | 39.48% | 72.15% | 6.80% |
