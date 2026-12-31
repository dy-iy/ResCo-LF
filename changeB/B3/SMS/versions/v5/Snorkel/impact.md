# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 614 | 58 |
| LF 覆盖 | 2744 → 2869 | 301 → 314 |
| LF 新增 / 丢失覆盖 | 125 / 0 | 13 / 0 |
| 聚合输出 | 2744 → 2869 | 301 → 314 |
| 新增 / 丢失输出 | 125 / 0 | 13 / 0 |
| 预测变化样本 | 368 | 43 |
| 类别翻转 | 243 | 30 |
| 投票未变但聚合预测变化 | 243 | 30 |
| LF 冲突 | 27 → 27 | 1 → 1 |
| 概率变化样本 | 974 | 106 |
| 最大概率差的均值 | 0.007555 | 0.005809 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.60% | 56.20% |
| 全量 Macro-F1 | 81.52% | 63.84% |

验证集：修复 13 · 退化 30 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_url_click_promo_spam | 59 | 6 |
| lf_first_person_activity_ham | 327 | 30 |
| lf_entity_placeholder_ham | 252 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 14df0e2e06cc02f2e2511b3107d28df9a230fdcd1525b73f4bddc805c6da53a3 | 99c21b9c983991c4d30931b6da3e17254b30557e948bbba1e99d3f2b6f307f54 |
| results/lf_votes.csv | 98c03de227c5f6d355e1c5491789fe34b79601a4b66b04db7b15024b6889c288 | f1ea1c787494d06658218a82cf7c310fb65a1fcecf5c6f0377898ba8dfa4fa06 |
| Snorkel/weak_labels.csv | 739ce95c4506f3519aa18bb126b5f9323ae7d63637ec2c24e6e92ace2ec7c965 | 9902f0ed449c5e06b4dfdfb2e9429a7d87cabf0af5e8adec1163fd3386d2f9ce |

</details>
