# v1 / simple_vote / TF-IDF + LR

训练 184/1256 条，移除弃权 1072 条。训练类别分布为 no collusion scam 10，collusion scam 174。

使用词级 1–2 gram，按验证集 collusion scam F1 选择 C=0.1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 43.83% | 30.47% | 0.00% | 60.95% |
| test | 639 | 44.44% | 30.77% | 0.00% | 61.54% |
