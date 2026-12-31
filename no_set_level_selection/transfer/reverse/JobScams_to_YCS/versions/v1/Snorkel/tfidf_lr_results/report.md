# v1 / Snorkel / TF-IDF + LR

训练 89/1256 条，移除弃权 1167 条。训练类别分布为 no collusion scam 76，collusion scam 13。

使用词级 1–2 gram，按验证集 collusion scam F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 56.49% | 36.78% | 72.08% | 1.47% |
| test | 639 | 55.71% | 36.10% | 71.50% | 0.70% |
