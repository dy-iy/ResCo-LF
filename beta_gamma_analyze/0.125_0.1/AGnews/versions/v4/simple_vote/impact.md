# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 7842 | 935 |
| LF 覆盖 | 40069 → 43216 | 4978 → 5388 |
| LF 新增 / 丢失覆盖 | 3733 / 586 | 464 / 54 |
| 聚合输出 | 38526 → 41698 | 4812 → 5222 |
| 新增 / 丢失输出 | 4124 / 952 | 511 / 101 |
| 预测变化样本 | 5089 | 613 |
| 类别翻转 | 13 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1978 → 2092 | 203 → 216 |
| 概率变化样本 | 5246 | 620 |
| 最大概率差的均值 | 0.037619 | 0.035708 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.75% | 39.28% |
| 全量 Macro-F1 | 50.97% | 54.68% |

验证集：修复 459 · 退化 35 · 新增误标 53


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 1015 | 112 |
| lf_sports_team_league_news | 1853 | 267 |
| lf_scitech_telecom_security | 2952 | 327 |
| lf_business_pharma_drug | 450 | 77 |
| lf_business_labor_employment | 1660 | 166 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 11f02aaa626eff2da4caaae5d17ad957278d059318707f17e033052d1890c793 | 1b0123093352cdb48ee6ad5c10d49d3223487cd63e0c8bc34675ad5757d9ab2b |
| results/lf_votes.csv | 1dbd509a918d6ba2f2a4cd33089d09313e864f0fc533d296b389c11cd802c31a | 6a467e26defefaf365bc84222a9046f40eca3d234c771b6c9030f62812de889c |
| simple_vote/weak_labels.csv | cd3f0d8f63897e9d664797947a9530bc1e4c17ab984778a4b9bad5e9cdfa94fb | c19e6565631b814371b6a849e89ed5957e99f582b1709aa46c1ed73f11f8cd23 |

</details>
