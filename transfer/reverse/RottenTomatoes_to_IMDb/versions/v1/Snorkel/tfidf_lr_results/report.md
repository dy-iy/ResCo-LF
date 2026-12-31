# v1 / Snorkel / TF-IDF + LR

训练 17708/20000 条，移除弃权 2292 条。训练类别分布为 Negative 8266，Positive 9442。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 86.16% | 86.13% | 85.50% | 86.76% |
| test | 2500 | 84.56% | 84.50% | 83.50% | 85.49% |
