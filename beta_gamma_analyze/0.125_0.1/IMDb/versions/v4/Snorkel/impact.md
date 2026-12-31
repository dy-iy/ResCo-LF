# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4584 | 587 |
| LF 覆盖 | 13445 → 14177 | 1683 → 1787 |
| LF 新增 / 丢失覆盖 | 732 / 0 | 104 / 0 |
| 聚合输出 | 13445 → 14177 | 1683 → 1787 |
| 新增 / 丢失输出 | 732 / 0 | 104 / 0 |
| 预测变化样本 | 1144 | 164 |
| 类别翻转 | 412 | 60 |
| 投票未变但聚合预测变化 | 116 | 21 |
| LF 冲突 | 1027 → 1449 | 131 → 174 |
| 概率变化样本 | 7983 | 1017 |
| 最大概率差的均值 | 0.040473 | 0.042693 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.32% | 60.00% |
| 全量 Macro-F1 | 63.37% | 69.44% |

验证集：修复 147 · 退化 5 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_neg_aspect_critique_balance | 1908 | 250 |
| lf_neg_personal_dislike_verdict | 1108 | 147 |
| lf_neg_tail_balance_v2 | 1399 | 204 |
| lf_pos_positive_surprise | 195 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 99ba05c47f921527c2f5bb044b28afc762424733b090d7091732bb36a72ef96b | 24d4c3f12f42c54bb869ccecdeb944f4d90e4de707449e78c1a0ee066f732d5e |
| results/lf_votes.csv | d12981b831e9be3b807443f15de91f9d5ab5c92e2d00cefc5b3b2edc53149a05 | bd7e7910c38b1c6d8b102f93030573ff3432097632a59e072af1b3cddda59b56 |
| Snorkel/weak_labels.csv | 38c93283297a7465bc0b3c3486dbf70adbfc36358a79abffc72db05f8f155778 | 19bd5f590ef2e3bcba5dcc4ba6afbb044659c81ecebe5977430b929f2ebac71a |

</details>
