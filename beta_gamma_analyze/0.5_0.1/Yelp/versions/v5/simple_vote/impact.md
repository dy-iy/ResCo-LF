# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 5805 | 759 |
| LF 覆盖 | 22279 → 23193 | 2856 → 2988 |
| LF 新增 / 丢失覆盖 | 1086 / 172 | 154 / 22 |
| 聚合输出 | 21107 → 21957 | 2724 → 2843 |
| 新增 / 丢失输出 | 1541 / 691 | 208 / 89 |
| 预测变化样本 | 2363 | 310 |
| 类别翻转 | 131 | 13 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2292 → 2799 | 267 → 347 |
| 概率变化样本 | 2998 | 384 |
| 最大概率差的均值 | 0.040215 | 0.041346 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.50% | 68.00% |
| 全量 Macro-F1 | 72.35% | 77.10% |

验证集：修复 195 · 退化 24 · 新增误标 26


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_mild_caveat_net | 660 | 78 |
| lf_neg_food_taste_defect | 4319 | 580 |
| lf_neg_past_great_downhill | 479 | 59 |
| lf_neg_contrast_tail_turn | 852 | 97 |
| lf_neg_longtext_net_verdict | 900 | 110 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 98a72ee0a9958017680deb75bd01ee908c58dcf70cacdb428807b15dcdf970e6 | 632f276e88ee18dbc90f91f80c64f4c75822265dcb9c202aa7e7f9ec694c9051 |
| results/lf_votes.csv | 581353ef45d8196ca55c5d4570b983ce1a79339afef7375c6f089486a7cc395c | 509310763525196283ac62cb9487d2931a7cd593ba22b5ec7da98e07a84898ba |
| simple_vote/weak_labels.csv | beac36c977656008d7d2910faae00420a294fff6e11e7543448aaa8574f246c8 | 364cad81a6b1bea3f02ee73788aa7ac6e3666693eadc3b52e9481732a5f361d6 |

</details>
