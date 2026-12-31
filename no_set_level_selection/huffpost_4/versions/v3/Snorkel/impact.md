# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1869 | 280 |
| LF 覆盖 | 3742 → 4988 | 551 → 732 |
| LF 新增 / 丢失覆盖 | 1246 / 0 | 181 / 0 |
| 聚合输出 | 3742 → 4988 | 551 → 732 |
| 新增 / 丢失输出 | 1246 / 0 | 181 / 0 |
| 预测变化样本 | 1306 | 188 |
| 类别翻转 | 60 | 7 |
| 投票未变但聚合预测变化 | 10 | 0 |
| LF 冲突 | 61 → 196 | 7 → 29 |
| 概率变化样本 | 4988 | 732 |
| 最大概率差的均值 | 0.053231 | 0.054910 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.48% | 34.78% |
| 全量 Macro-F1 | 41.96% | 50.40% |

验证集：修复 138 · 退化 2 · 新增误标 46


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_internet_platforms | 881 | 124 |
| lf_world_governance_elections | 435 | 70 |
| lf_scitech_bio_health | 155 | 20 |
| lf_business_labor_wages | 202 | 40 |
| lf_business_profile_smallbiz | 246 | 34 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 08ffe67a803270b2ea1e2801d5dd3d130c9b9f59d40a2a1b5e5cfccf395f6fa3 | 40550d3e801c2b67d9dd058c7a227195a3f66819692dc1bc6c1b52600f1a9a0b |
| results/lf_votes.csv | 71f907adf22b403482d733e6dc9d5635e13feccabdc8a1a96c2c144a3acf9770 | 9841dd529b841d38980a508ca9fc9adc7ab9df96ff4d670b631cd6317576cc9b |
| Snorkel/weak_labels.csv | 31dfac2a067cfd7ef71e07f1b5857083ae07c250d95d851cac811d3f816f1d65 | 75f679374a10f04ff947360f01eb300d68a2ca4aae670526fccfdb79a95768cc |

</details>
