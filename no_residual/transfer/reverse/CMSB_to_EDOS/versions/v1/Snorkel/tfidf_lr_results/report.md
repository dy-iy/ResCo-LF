# v1 / Snorkel / TF-IDF + LR

训练 8959/14000 条，移除弃权 5041 条。训练类别分布为 not sexist 6731，sexist 2228。

使用词级 1–2 gram，按验证集 sexist F1 选择 C=10，随机种子为 42。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 66.75% | 61.69% | 75.61% | 47.76% |
| test | 4000 | 66.45% | 61.60% | 75.25% | 47.94% |
