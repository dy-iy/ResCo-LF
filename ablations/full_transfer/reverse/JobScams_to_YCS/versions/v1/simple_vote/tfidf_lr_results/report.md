# v1 / simple_vote / TF-IDF + LR

训练 109/1256 条，移除弃权 1147 条。训练类别分布为 no collusion scam 97，collusion scam 12。

使用词级 1–2 gram，按验证集 collusion scam F1 选择 C=0.1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 56.17% | 35.97% | 71.93% | 0.00% |
| test | 639 | 55.56% | 35.71% | 71.43% | 0.00% |
