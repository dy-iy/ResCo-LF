# v1 / simple_vote / TF-IDF + LR

训练 10652/12815 条，移除弃权 2163 条。训练类别分布为 negative 1264，positive 9388。

使用词级 1–2 gram，按验证集 positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1830 | 91.37% | 81.26% | 67.49% | 95.02% |
| test | 3662 | 91.89% | 82.93% | 70.56% | 95.30% |
