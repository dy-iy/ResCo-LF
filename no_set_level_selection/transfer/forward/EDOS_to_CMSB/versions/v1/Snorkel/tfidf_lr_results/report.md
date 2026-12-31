# v1 / Snorkel / TF-IDF + LR

训练 753/1823 条，移除弃权 1070 条。训练类别分布为 non-sexist 663，sexist 90。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | non-sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 260 | 53.08% | 36.78% | 68.88% | 4.69% |
| test | 521 | 53.36% | 36.58% | 69.20% | 3.95% |
