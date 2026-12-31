# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 243 | 30 |
| LF 覆盖 | 127 → 329 | 14 → 41 |
| LF 新增 / 丢失覆盖 | 202 / 0 | 27 / 0 |
| 聚合输出 | 127 → 329 | 14 → 41 |
| 新增 / 丢失输出 | 202 / 0 | 27 / 0 |
| 预测变化样本 | 227 | 29 |
| 类别翻转 | 25 | 2 |
| 投票未变但聚合预测变化 | 23 | 2 |
| LF 冲突 | 0 → 2 | 0 → 0 |
| 概率变化样本 | 329 | 41 |
| 最大概率差的均值 | 0.066359 | 0.055986 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.23% | 13.46% |
| 全量 Macro-F1 | 8.14% | 23.14% |

验证集：修复 25 · 退化 1 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_praise_respect | 104 | 14 |
| lf_nonsexist_womens_day | 138 | 16 |
| lf_sexist_group_neg | 14 | 3 |
| lf_sexist_prescriptive_role | 13 | 2 |
| lf_sexist_dismiss_women_activity | 4 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 397c2ae6d7f122d837ddc361c6f5ac804f6e96b12e182fc0a78b1a5ea127f818 | 7c03edd57c3a2e3768c744d0c9ecfb1104fd3e4420191e97be93aedbb3e9f942 |
| results/lf_votes.csv | c85d71978115298dfdd60e17413bc7d8f70bedd0e2dc8c7f94d68890e8e105a6 | 242b027f9d32dfbebb8d6c5ec938d0f9a636921db24b0bae586b6a56e1cfcd68 |
| Snorkel/weak_labels.csv | 3db8c196fd8aa3acb2f0645ceb7d2a908c6fe20b436fbb1c64cbe3e9eb28d6bf | 8a162b4030b25ba3fecae628a84bf6622ced7252c821a5d899fad2acd983df58 |

</details>
