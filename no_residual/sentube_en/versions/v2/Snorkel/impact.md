# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 7199 | 1096 |
| LF 覆盖 | 961 → 7390 | 77 → 1109 |
| LF 新增 / 丢失覆盖 | 6465 / 36 | 1041 / 9 |
| 聚合输出 | 961 → 7390 | 77 → 1109 |
| 新增 / 丢失输出 | 6465 / 36 | 1041 / 9 |
| 预测变化样本 | 6567 | 1053 |
| 类别翻转 | 66 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 37 → 47 | 2 → 3 |
| 概率变化样本 | 7420 | 1117 |
| 最大概率差的均值 | 0.019395 | 0.019556 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.37% | 67.98% |
| 全量 Macro-F1 | 12.65% | 58.44% |

验证集：修复 1027 · 退化 8 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_feature_question | 128 | 17 |
| lf_casual_short_no_promo | 6246 | 961 |
| lf_promo_cta_link | 199 | 19 |
| lf_promo_rewards_signup | 39 | 9 |
| lf_opinion_net_polarity | 1729 | 246 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2989317b5dd54c72cfedf49ee025bec70a3ab343593aaa583b8e0ce6484b5022 | a7efbd1a9ffb20e4e9cd94137fb10a81df1ccc303d569a7fd49f93eb6b3f8599 |
| results/lf_votes.csv | e108a87237af0af02c8a2e664f17d59ca0e10c01342fc7c4e2333c9ca23ab076 | 6e77f42273d0fbb1aada99993aaa9168be48b5f3b14196edeaa0a54425a9c119 |
| Snorkel/weak_labels.csv | 5bd00ede71544ea5ad5dd026332b1e913ded83f3832eb232505bd0e74a6c58b2 | 2335557847409f1a5031ff194964d9e4d08f1a923908e5a1520ac92d04130bf6 |

</details>
