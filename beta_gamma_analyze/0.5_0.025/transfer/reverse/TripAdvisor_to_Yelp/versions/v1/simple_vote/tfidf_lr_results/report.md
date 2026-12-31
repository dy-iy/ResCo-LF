# v1 / simple_vote / TF-IDF + LR

训练 13351/30400 条，移除弃权 17049 条。训练类别分布为 Negative 7429，Positive 5922。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.84% | 87.82% | 88.32% | 87.32% |
| test | 3800 | 90.18% | 90.18% | 90.22% | 90.15% |
