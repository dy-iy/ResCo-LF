# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 15652 | 1880 |
| LF 覆盖 | 49994 → 54961 | 6195 → 6841 |
| LF 新增 / 丢失覆盖 | 5055 / 88 | 662 / 16 |
| 聚合输出 | 48416 → 53311 | 6010 → 6617 |
| 新增 / 丢失输出 | 5532 / 637 | 701 / 94 |
| 预测变化样本 | 6169 | 795 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2757 → 2914 | 307 → 345 |
| 概率变化样本 | 6944 | 880 |
| 最大概率差的均值 | 0.046041 | 0.047556 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.88% | 49.98% |
| 全量 Macro-F1 | 61.08% | 64.45% |

验证集：修复 550 · 退化 58 · 新增误标 151


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_computing | 836 | 87 |
| lf_world_diplomacy_conflict | 6637 | 804 |
| lf_scitech_nature_signals | 4531 | 562 |
| lf_scitech_media_telecom | 2473 | 320 |
| lf_business_legal_distress | 1565 | 156 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1eb433e536fe84ae7daeb194755594e11ff1a55cde8f8556644fc1245e79864d | e41427dad5b49764eb74594189d18d300211b28612da81980f5bfba2c662a096 |
| results/lf_votes.csv | 7199b234684e875956366461dae3c7ec56bc58b7532edf9bfd99b370610bd82d | 1442b73a51133c840e863269c5aef679f2d8a6f036861de86f949e745f4e9c2e |
| simple_vote/weak_labels.csv | 40b033d178617c9222b214442bd685a0241008482f9e4fb2619397966bacdb09 | dd6f8e0a92afcfc368ed76cc53527537bb53da56d4ca8ca37803dc2dc1b9e6ab |

</details>
