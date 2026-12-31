# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1977 | 299 |
| LF 覆盖 | 5697 → 6103 | 813 → 884 |
| LF 新增 / 丢失覆盖 | 617 / 211 | 98 / 27 |
| 聚合输出 | 5478 → 5954 | 777 → 858 |
| 新增 / 丢失输出 | 732 / 256 | 118 / 37 |
| 预测变化样本 | 998 | 155 |
| 类别翻转 | 10 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 280 → 221 | 47 → 37 |
| 概率变化样本 | 1033 | 163 |
| 最大概率差的均值 | 0.054228 | 0.058821 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.14% | 41.98% |
| 全量 Macro-F1 | 50.78% | 56.70% |

验证集：修复 109 · 退化 19 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_platform_and_science | 353 | 50 |
| lf_world_authority_unrest | 26 | 7 |
| lf_sports_star_highlight | 651 | 95 |
| lf_world_incident_authority | 231 | 40 |
| lf_world_leaders_diplomacy | 203 | 30 |
| lf_business_consumer_market | 500 | 72 |
| lf_business_workplace_advice | 94 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee916136fe57b1776e5818338e36dab822e2f79dedb94a6bd38ab1f81ae5b27c | 8abe4a79eb94709736441e5dec31ec20fd3f14f9b42cd0889b560486547dc013 |
| results/lf_votes.csv | 36ba7225325c98246a94ef690eb92dac0d87e3c5e56be9836423544250fba749 | aaf4b9a44932b5f7111bce807fe1c71e0367057215707d3d343d4494df3a64ab |
| simple_vote/weak_labels.csv | e25b2915195010d52f7f3640c83e845ad083ffb8b6e7c8baa273fad328a8ef8b | be4441ddb2daf15c1f26511bf6334a268d3d91b78bad26f9635e219f846b0304 |

</details>
