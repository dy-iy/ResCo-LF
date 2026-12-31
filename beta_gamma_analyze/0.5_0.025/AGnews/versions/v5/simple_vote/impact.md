# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 10784 | 1365 |
| LF 覆盖 | 49972 → 51807 | 6219 → 6545 |
| LF 新增 / 丢失覆盖 | 2637 / 802 | 400 / 74 |
| 聚合输出 | 47770 → 49966 | 5959 → 6342 |
| 新增 / 丢失输出 | 3266 / 1070 | 480 / 97 |
| 预测变化样本 | 4349 | 577 |
| 类别翻转 | 13 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3541 → 3185 | 373 → 337 |
| 概率变化样本 | 4720 | 608 |
| 最大概率差的均值 | 0.031599 | 0.033467 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.68% | 47.57% |
| 全量 Macro-F1 | 59.65% | 62.22% |

验证集：修复 399 · 退化 53 · 新增误标 81


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 1689 | 176 |
| lf_world_disaster_casualties | 1184 | 138 |
| lf_biz_energy_oil_companies | 2801 | 233 |
| lf_world_diplomacy_state | 4913 | 758 |
| lf_biz_fda_drug_safety | 415 | 76 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | aa967ff5c819bb87d8640de501470086bdf38ae41f6d529955b92c4d03922f5c | e607b1d86d0bd063e81cdc0cd35ad62d96ebedd27d4aff827f7f9d5501ef9ca0 |
| results/lf_votes.csv | 8a8702a6b5bf803baa35a0d39a41f0f63c5b4b9eb80eed72a9979c346cf773d3 | 03420eaf096cfae1c830488d0f72b589b7bf29464b402421b460124af02f1aeb |
| simple_vote/weak_labels.csv | 215b5c29899d76eeb4c257c93978b6ae32e2b1d2d91ee35145c3fd30130c9946 | e64b362cf9a27d0e5662d3371abf475b3758e57139318ce7cf8a9c7613c961ec |

</details>
