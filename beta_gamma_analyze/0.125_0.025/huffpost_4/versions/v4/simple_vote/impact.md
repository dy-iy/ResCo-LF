# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 3183 | 472 |
| LF 覆盖 | 5664 → 6937 | 823 → 1006 |
| LF 新增 / 丢失覆盖 | 1273 / 0 | 183 / 0 |
| 聚合输出 | 5491 → 6568 | 798 → 956 |
| 新增 / 丢失输出 | 1298 / 221 | 184 / 26 |
| 预测变化样本 | 1519 | 210 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 226 → 594 | 36 → 91 |
| 概率变化样本 | 1700 | 245 |
| 最大概率差的均值 | 0.083698 | 0.083154 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.29% | 46.38% |
| 全量 Macro-F1 | 54.33% | 61.71% |

验证集：修复 151 · 退化 19 · 新增误标 33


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
| simple_vote/metrics.json | c728fff25e25a0d7290c7802a59c83ce7fe7ebd1926c62694f5f664110ca8cbf | 1e0ea7f69d38e8e495883ece0f8c5e6722afe71df3e464ac437bda4caa6f456c |
| results/lf_votes.csv | d81b98b873137f40d4ba2e9a9ef1a91b3caa9d98d8d2705f857e8a3de060d9e5 | 0b84b05c0b02c456427401a5265ef68b18ae19b385cc40aa1bbd5a0918b63f17 |
| simple_vote/weak_labels.csv | d09f516f35224a6c78bbdaa44ffe9e398ab14f2c061f6ba5ae546f0ee101706c | 4784ba1ed00815cd466faea8d07377005626b4e5454b5e88d56af0241f909143 |

</details>
