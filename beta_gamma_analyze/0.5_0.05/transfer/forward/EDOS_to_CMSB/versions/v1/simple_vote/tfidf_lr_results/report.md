# v1 / simple_vote / TF-IDF + LR

训练 465/1823 条，移除弃权 1358 条。训练类别分布为 non-sexist 429，sexist 36。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=0.1，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 53.08% | 34.67% | 69.35% | 0.00% |
| test | 521 | 53.17% | 34.71% | 69.42% | 0.00% |
