# v1 / simple_vote / TF-IDF + LR

训练 9526/12815 条，移除弃权 3289 条。训练类别分布为 negative 672，positive 8854。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 87.81% | 69.95% | 46.78% | 93.12% |
| test | 3662 | 88.48% | 72.42% | 51.38% | 93.46% |
