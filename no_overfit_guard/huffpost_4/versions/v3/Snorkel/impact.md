# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1433 | 202 |
| LF 覆盖 | 4691 → 5312 | 704 → 782 |
| LF 新增 / 丢失覆盖 | 621 / 0 | 78 / 0 |
| 聚合输出 | 4691 → 5312 | 704 → 782 |
| 新增 / 丢失输出 | 621 / 0 | 78 / 0 |
| 预测变化样本 | 675 | 90 |
| 类别翻转 | 54 | 12 |
| 投票未变但聚合预测变化 | 14 | 2 |
| LF 冲突 | 174 → 242 | 26 → 35 |
| 概率变化样本 | 5312 | 782 |
| 最大概率差的均值 | 0.057460 | 0.056180 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.08% | 37.84% |
| 全量 Macro-F1 | 48.18% | 53.10% |

验证集：修复 76 · 退化 6 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_intl_actor | 432 | 59 |
| lf_business_labor_work | 336 | 49 |
| lf_world_incident_casualty | 128 | 16 |
| lf_scitech_origin_nature | 358 | 54 |
| lf_business_money_career | 231 | 31 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c7e70c4a4e419cbecd597429b9b1f8c11cdce52e490e7b047a58368a4352e8c1 | 25e660fd91f30758df5f4abb2066bc4c2e910091c35404d6401a7a44450b2ac5 |
| results/lf_votes.csv | 64a918bce4d96f77dfdb1ba18f35d7432d5490aa31abee0bf156d62bdac3ab61 | 726dc1f50be8dc91951f2cc10535bda5dc4936888a91b59d056625b7507a5383 |
| Snorkel/weak_labels.csv | eef27158d69e0a3f461e143b3ed819a2c49b243e7c7e21aedfefd596946add20 | d371d055e2184b56a51a15859ba51f5feb10fa4cb70c71ec2c39125eb6c5b5fb |

</details>
