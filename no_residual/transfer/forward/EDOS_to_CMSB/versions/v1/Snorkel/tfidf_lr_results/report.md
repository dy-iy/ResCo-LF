# v1 / Snorkel / TF-IDF + LR

训练 208/1823 条，移除弃权 1615 条。训练类别分布为 non-sexist 155，sexist 53。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 56.54% | 43.47% | 70.65% | 16.30% |
| test | 521 | 55.66% | 41.55% | 70.27% | 12.83% |
