# v1 / simple_vote / TF-IDF + LR

训练 14542/30400 条，移除弃权 15858 条。训练类别分布为 Negative 8052，Positive 6490。

使用词级 1–2 gram，按验证集 Positive F1 选择 C=1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.50% | 87.48% | 88.03% | 86.93% |
| test | 3800 | 89.63% | 89.63% | 89.69% | 89.57% |
