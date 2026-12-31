# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3183 | 472 |
| LF 覆盖 | 5664 → 6937 | 823 → 1006 |
| LF 新增 / 丢失覆盖 | 1273 / 0 | 183 / 0 |
| 聚合输出 | 5664 → 6937 | 823 → 1006 |
| 新增 / 丢失输出 | 1273 / 0 | 183 / 0 |
| 预测变化样本 | 1439 | 209 |
| 类别翻转 | 166 | 26 |
| 投票未变但聚合预测变化 | 50 | 10 |
| LF 冲突 | 226 → 594 | 36 → 91 |
| 概率变化样本 | 6931 | 1006 |
| 最大概率差的均值 | 0.115222 | 0.116715 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.04% | 47.72% |
| 全量 Macro-F1 | 54.86% | 62.28% |

验证集：修复 158 · 退化 15 · 新增误标 48


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_geo_incident_lex | 1129 | 154 |
| lf_sci_digital_platform_lex | 794 | 127 |
| lf_business_market_consumer_lex | 924 | 154 |
| lf_sci_health_brain_lex | 410 | 53 |
| lf_sci_study_report_pattern | 184 | 25 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2bdb4b7edbf8e2dd4dfd7718a34165fdbfd3f975fafce8ba0a29c234ab82d423 | f47d78121d4c775d86a4ef6399117f818b047ca0c418adeab67fbdf4a80a19e7 |
| results/lf_votes.csv | d81b98b873137f40d4ba2e9a9ef1a91b3caa9d98d8d2705f857e8a3de060d9e5 | 0b84b05c0b02c456427401a5265ef68b18ae19b385cc40aa1bbd5a0918b63f17 |
| Snorkel/weak_labels.csv | ec357cb6b84913be786eb7192c0c414a9f92e572c83692fcb37c9a15c5038fc2 | f5416cc92968f7a4ed7316b0203a46cd7dd28cef3039fc1ccbc8e51752c46096 |

</details>
