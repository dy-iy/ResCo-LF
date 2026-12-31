# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 19674 | 2254 |
| LF 覆盖 | 42254 → 49969 | 5180 → 6139 |
| LF 新增 / 丢失覆盖 | 8360 / 645 | 1007 / 48 |
| 聚合输出 | 42254 → 49969 | 5180 → 6139 |
| 新增 / 丢失输出 | 8360 / 645 | 1007 / 48 |
| 预测变化样本 | 10410 | 1205 |
| 类别翻转 | 1405 | 150 |
| 投票未变但聚合预测变化 | 205 | 17 |
| LF 冲突 | 2242 → 2975 | 246 → 317 |
| 概率变化样本 | 50614 | 6187 |
| 最大概率差的均值 | 0.121677 | 0.116611 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.17% | 46.08% |
| 全量 Macro-F1 | 53.34% | 60.91% |

验证集：修复 1028 · 退化 79 · 新增误标 127


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 1703 | 158 |
| lf_sports_stats_pattern | 2497 | 501 |
| lf_biz_finance_lexicon | 9974 | 967 |
| lf_tech_web_services | 3865 | 414 |
| lf_biz_market_commodity | 5121 | 517 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 32c2b6d98ee213af7d589d2d41718d85cbc72c863e6dff4043d74f26ea56aeba | b189cb2052584bc95814d5a1cc5eb1ae5ef8bd475a6068b8e2b04abeb10d0854 |
| results/lf_votes.csv | ee73fdf57b031b2b60d3fb51d16222fb98e90c1fbbffe92a904bf86196bc5d89 | fb2b4148e38dab4557e8bd4130e78a5722e1097dfb10d247ede43fb506696521 |
| Snorkel/weak_labels.csv | 177524f4b90d498d94c63f316135be34a8e8c44e10f6d384473f66c35f976e62 | 8c30a511e7973b1fc632e04fff8a4457d3eb74b22b192001b757295c47fc5501 |

</details>
