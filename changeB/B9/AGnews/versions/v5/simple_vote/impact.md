# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 5845 | 746 |
| LF 覆盖 | 47099 → 48333 | 5801 → 6003 |
| LF 新增 / 丢失覆盖 | 1234 / 0 | 202 / 0 |
| 聚合输出 | 45799 → 47105 | 5668 → 5881 |
| 新增 / 丢失输出 | 1499 / 193 | 223 / 10 |
| 预测变化样本 | 1696 | 235 |
| 类别翻转 | 4 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2391 → 2584 | 216 → 232 |
| 概率变化样本 | 2199 | 267 |
| 最大概率差的均值 | 0.011404 | 0.013698 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.17% | 44.87% |
| 全量 Macro-F1 | 58.54% | 60.16% |

验证集：修复 211 · 退化 7 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_statline | 460 | 259 |
| lf_biz_corporate_context | 3018 | 243 |
| lf_scitech_research_device | 764 | 90 |
| lf_sports_league_roster | 1037 | 100 |
| lf_biz_deal_currency | 769 | 92 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 484d04bdc3910961baf97d1baa5ac6176cd2cf9854933e1532872fd6866b3d9d | 4ab9e3d69a09d6b35090eacb9f13fdadca27ff39cb75cf80fd292c1bb256801e |
| results/lf_votes.csv | f6ae753dd8e1859e63c506539706d5ed25d237aa57ede9659c550d2ffc41dbf5 | a606d1dba05bff772cd3efc8ee69ed2dc9bb62db7fc981524b21c699e35407a0 |
| simple_vote/weak_labels.csv | 5284b257d44a26d936790a1959ca59adf46e408b7834d2d527a4703d03d5bc76 | 10ed6ce30cab1b09c394e2c907f679a2159a01559a2c25dc891cb4c429e2a45c |

</details>
