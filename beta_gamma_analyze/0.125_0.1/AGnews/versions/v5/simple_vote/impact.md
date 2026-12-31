# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 28724 | 3213 |
| LF 覆盖 | 43216 → 55210 | 5388 → 6682 |
| LF 新增 / 丢失覆盖 | 11994 / 0 | 1294 / 0 |
| 聚合输出 | 41698 → 52951 | 5222 → 6380 |
| 新增 / 丢失输出 | 12582 / 1329 | 1340 / 182 |
| 预测变化样本 | 13988 | 1525 |
| 类别翻转 | 77 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2092 → 4035 | 216 → 434 |
| 概率变化样本 | 14934 | 1603 |
| 最大概率差的均值 | 0.103219 | 0.089650 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.28% | 48.21% |
| 全量 Macro-F1 | 54.68% | 62.81% |

验证集：修复 1178 · 退化 107 · 新增误标 164


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_affairs_balance | 9864 | 1293 |
| lf_business_market_balance | 12801 | 1263 |
| lf_scitech_web_services | 6291 | 661 |
| lf_business_oil_prices | 2670 | 196 |
| lf_business_exec_leadership | 146 | 35 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1b0123093352cdb48ee6ad5c10d49d3223487cd63e0c8bc34675ad5757d9ab2b | 4e8f2f58f44936652d29178478fca792cfac98091904d45ecd841de67f316157 |
| results/lf_votes.csv | 6a467e26defefaf365bc84222a9046f40eca3d234c771b6c9030f62812de889c | d5297c50e651eed2b9898ae15d9ba4f4fb3312ffe5494caaeaac6a099fd703e4 |
| simple_vote/weak_labels.csv | c19e6565631b814371b6a849e89ed5957e99f582b1709aa46c1ed73f11f8cd23 | ea2f9752df6be81c6c039c335faf22e8aca011f3e8ad30752a2562bc5095da5e |

</details>
