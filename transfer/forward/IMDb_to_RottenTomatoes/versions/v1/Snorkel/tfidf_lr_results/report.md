# v1 / Snorkel / TF-IDF + LR

训练 308/8526 条，移除弃权 8218 条。训练类别分布为 negative 155，positive 153。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 60.56% | 59.94% | 64.94% | 54.94% |
| test | 1066 | 59.76% | 59.08% | 64.34% | 53.82% |
