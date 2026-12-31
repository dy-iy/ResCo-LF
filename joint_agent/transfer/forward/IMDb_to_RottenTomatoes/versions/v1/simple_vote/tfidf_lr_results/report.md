# v1 / simple_vote / TF-IDF + LR

训练 121/8526 条，移除弃权 8405 条。训练类别分布为 negative 55，positive 66。

使用词级 1–2 gram，按验证集 positive F1 选择 C=0.1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | negative F1 | positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 1065 | 50.05% | 33.35% | 0.00% | 66.71% |
| test | 1066 | 50.00% | 33.33% | 0.00% | 66.67% |
