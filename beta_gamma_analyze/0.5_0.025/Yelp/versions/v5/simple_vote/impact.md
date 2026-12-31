# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7203 | 936 |
| LF 覆盖 | 21488 → 21923 | 2770 → 2828 |
| LF 新增 / 丢失覆盖 | 772 / 337 | 99 / 41 |
| 聚合输出 | 20396 → 20879 | 2651 → 2717 |
| 新增 / 丢失输出 | 1165 / 682 | 142 / 76 |
| 预测变化样本 | 1885 | 226 |
| 类别翻转 | 38 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2286 → 2351 | 266 → 276 |
| 概率变化样本 | 2774 | 341 |
| 最大概率差的均值 | 0.034084 | 0.033626 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.58% | 65.13% |
| 全量 Macro-F1 | 72.62% | 75.16% |

验证集：修复 122 · 退化 25 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_service | 162 | 15 |
| lf_pos_contrast_lexicon | 1584 | 199 |
| lf_neg_order_food_fail | 1900 | 262 |
| lf_neg_service_escalation | 950 | 120 |
| lf_pos_recommend_return | 3435 | 447 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | eb7a1fe77a36932b0cd86cb311a3822b675e972e4e18cb035a755c9c180c92de | 501bf0b51ed4c29659ea7d077b2301b5dcb7124bf1260bc66f0fcbb2fa5a434e |
| results/lf_votes.csv | 79519f3350811720bec1352426e37451708c4694590d1fa3942e9918b1ce3705 | 2e2a1c4a6668999e28fcaeb17fd61257ff974732ffb9957b1a8429a02d58ff9e |
| simple_vote/weak_labels.csv | 088012703db18bb372b9b33e27ec48541befbf712615c790f110bb17cabcd8b6 | 5f0309e0ec999f2640d76368cea7aefc3d634ab533ea18c6657fedece84c0490 |

</details>
