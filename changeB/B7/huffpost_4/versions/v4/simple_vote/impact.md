# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1958 | 306 |
| LF 覆盖 | 5897 → 6204 | 853 → 906 |
| LF 新增 / 丢失覆盖 | 307 / 0 | 53 / 0 |
| 聚合输出 | 5734 → 6050 | 832 → 884 |
| 新增 / 丢失输出 | 335 / 19 | 56 / 4 |
| 预测变化样本 | 354 | 60 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 224 → 244 | 32 → 36 |
| 概率变化样本 | 377 | 66 |
| 最大概率差的均值 | 0.018832 | 0.022446 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.88% | 42.51% |
| 全量 Macro-F1 | 55.46% | 57.86% |

验证集：修复 51 · 退化 2 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_athlete_competition | 1114 | 166 |
| lf_business_career_advice | 177 | 30 |
| lf_world_foreign_politics | 227 | 43 |
| lf_business_money_economy | 284 | 48 |
| lf_scitech_science_terms | 199 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 120847e92c0166dc836aa31d146837721e9c1ee4497b9c5d0e8af9d713403fe4 | 6fb74903f5b37ade5d406b65b12942877851140337eca72ab199245e2357e5fd |
| results/lf_votes.csv | 8991c5363f58ad59f79bb9333a8f87e5ecf8ff8ee8e76836ce75b26008391944 | 504b45c097c910e4344e6f8fd9c169870d29287feae92f03381bd27390d03f20 |
| simple_vote/weak_labels.csv | ee8870a1c34ad12046628867432cc8f7851fed31254c4327545d9c88f602ba7d | 17c57de17066de8bbefef05a979a8ace1fd11139d3bef384324daf87565ec4d8 |

</details>
