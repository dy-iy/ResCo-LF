# v1 / Snorkel / TF-IDF + LR

训练 9622/12815 条，移除弃权 3193 条。训练类别分布为 negative 728，positive 8894。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 87.43% | 68.55% | 44.17% | 92.92% |
| test | 3662 | 87.60% | 69.22% | 45.43% | 93.01% |
