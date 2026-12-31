# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 14978 | 1986 |
| LF 覆盖 | 18250 → 22279 | 2353 → 2856 |
| LF 新增 / 丢失覆盖 | 4029 / 0 | 503 / 0 |
| 聚合输出 | 17607 → 21107 | 2287 → 2724 |
| 新增 / 丢失输出 | 4359 / 859 | 531 / 94 |
| 预测变化样本 | 5230 | 626 |
| 类别翻转 | 12 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1204 → 2292 | 133 → 267 |
| 概率变化样本 | 5692 | 694 |
| 最大概率差的均值 | 0.084715 | 0.082865 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.05% | 63.50% |
| 全量 Macro-F1 | 69.55% | 72.35% |

验证集：修复 352 · 退化 69 · 新增误标 180


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_mild_caveat_net | 13653 | 1799 |
| lf_neg_wanted_to_like_disappointed | 1070 | 166 |
| lf_neg_value_money_complaint | 124 | 17 |
| lf_pos_dismiss_negative_reviews | 388 | 48 |
| lf_neg_decline_and_lukewarm_tail | 118 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 7870dee676e76de9a805ceabaf3c305417bdd74abd145aa5edd3f64a1a76ca5f | 98a72ee0a9958017680deb75bd01ee908c58dcf70cacdb428807b15dcdf970e6 |
| results/lf_votes.csv | e46d40768f840e0ed6d54458c2992ee515c19c9cb28dbd8bf260da8e689c0bdb | 581353ef45d8196ca55c5d4570b983ce1a79339afef7375c6f089486a7cc395c |
| simple_vote/weak_labels.csv | adcb1d746e497dc7aacaa18a339d114016ba4fd289f05b1d6ebda69d14f5fe63 | beac36c977656008d7d2910faae00420a294fff6e11e7543448aaa8574f246c8 |

</details>
