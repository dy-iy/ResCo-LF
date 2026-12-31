# v1 / Snorkel / TF-IDF + LR

训练 13572/30400 条，移除弃权 16828 条。训练类别分布为 Negative 8012，Positive 5560。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.18% | 87.13% | 87.97% | 86.29% |
| test | 3800 | 88.37% | 88.36% | 88.62% | 88.11% |
