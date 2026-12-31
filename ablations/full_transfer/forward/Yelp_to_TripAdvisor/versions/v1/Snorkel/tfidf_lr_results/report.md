# v1 / Snorkel / TF-IDF + LR

训练 10018/12815 条，移除弃权 2797 条。训练类别分布为 negative 461，positive 9557。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 84.26% | 54.97% | 18.64% | 91.29% |
| test | 3662 | 84.49% | 56.15% | 20.89% | 91.40% |
