# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 16031 | 2092 |
| LF 覆盖 | 21199 → 23910 | 2714 → 3062 |
| LF 新增 / 丢失覆盖 | 2921 / 210 | 367 / 19 |
| 聚合输出 | 21199 → 23910 | 2714 → 3062 |
| 新增 / 丢失输出 | 2921 / 210 | 367 / 19 |
| 预测变化样本 | 3765 | 486 |
| 类别翻转 | 634 | 100 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 2033 → 3134 | 244 → 411 |
| 概率变化样本 | 17612 | 2204 |
| 最大概率差的均值 | 0.079542 | 0.083108 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.42% | 71.08% |
| 全量 Macro-F1 | 71.68% | 78.44% |

验证集：修复 372 · 退化 43 · 新增误标 95


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_warm_lexicon_balance | 1276 | 153 |
| lf_neg_call_wait_lexbalance | 7013 | 914 |
| lf_neg_expectation_gap_balance | 3741 | 459 |
| lf_pos_value_recommend_balance | 6297 | 879 |
| lf_neg_wait_or_charge_pattern | 2375 | 296 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a577c9c63b77d15c29f19e0b9e67c57453ba830ff3acdb454d9a697249a73d4e | 6e52e6e584fc269ffdde5585a1f226332efe4dc3618c42df0620f4d6d7d1e45a |
| results/lf_votes.csv | 2c108978ade609569693ad13560210f1308a87bb831bd39126cab1a84321fa43 | 72a322f5e760d65d74ec107ac365e0a6a6286353043ab72dce12a9477c8c23d0 |
| Snorkel/weak_labels.csv | 1d32771d2a6e4ea76059c7979f620e743bcb96d56bbc6b5d22d75fdb5b18f4bc | bcb9bf05783d77a96b196edb78598d49efb563cac549cf80ab628e7c29db5643 |

</details>
