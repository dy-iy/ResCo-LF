# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 28724 | 3213 |
| LF 覆盖 | 43216 → 55210 | 5388 → 6682 |
| LF 新增 / 丢失覆盖 | 11994 / 0 | 1294 / 0 |
| 聚合输出 | 43216 → 55210 | 5388 → 6682 |
| 新增 / 丢失输出 | 11994 / 0 | 1294 / 0 |
| 预测变化样本 | 13667 | 1506 |
| 类别翻转 | 1673 | 212 |
| 投票未变但聚合预测变化 | 237 | 40 |
| LF 冲突 | 2092 → 4035 | 216 → 434 |
| 概率变化样本 | 55210 | 6682 |
| 最大概率差的均值 | 0.183243 | 0.173291 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.12% | 49.30% |
| 全量 Macro-F1 | 55.35% | 63.21% |

验证集：修复 1217 · 退化 115 · 新增误标 265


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
| Snorkel/metrics.json | 599bb695d486db50cdf0ce4514d3197c89cce9f4a30ba79088249de10d5c0a7d | 1e8af33e663c3746bab921159474d526025805e5044de0ef6c6938bf715bace8 |
| results/lf_votes.csv | 6a467e26defefaf365bc84222a9046f40eca3d234c771b6c9030f62812de889c | d5297c50e651eed2b9898ae15d9ba4f4fb3312ffe5494caaeaac6a099fd703e4 |
| Snorkel/weak_labels.csv | d3bfd09c47f32b90c95382efff080fce116f51beabc9c17f4d84b5e6e8da6c72 | 77188970da11fdada1ce88648ae3393fdd046cd1f53c822272ef432b05c5feb9 |

</details>
