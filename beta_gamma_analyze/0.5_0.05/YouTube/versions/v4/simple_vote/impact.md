# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 474 | 33 |
| LF 覆盖 | 1007 → 1105 | 83 → 94 |
| LF 新增 / 丢失覆盖 | 98 / 0 | 11 / 0 |
| 聚合输出 | 992 → 1088 | 82 → 93 |
| 新增 / 丢失输出 | 100 / 4 | 11 / 0 |
| 预测变化样本 | 104 | 11 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 21 → 31 | 4 → 4 |
| 概率变化样本 | 110 | 14 |
| 最大概率差的均值 | 0.031584 | 0.047917 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.50% | 76.67% |
| 全量 Macro-F1 | 79.56% | 86.48% |

验证集：修复 11 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_lexicon_balance | 426 | 30 |
| lf_soft_like_request_spam | 95 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d5191a7aebd1c98bef1050cf09adbe3f3f8c74fb82afcffa33a2101e5bac805c | 9141fb8e6307ff128a7915c8cd33e047d8b3b2d18187b021876c932a07730f83 |
| results/lf_votes.csv | ef99e3ddb59ef4d8a406dac572d54a88baecd43339f0e6c4af801845aba2aecf | 4d0f517c0c9b6fc112cfd405a1731c637ace41990c0a7c5db9cbc54bad4ae119 |
| simple_vote/weak_labels.csv | a6dd29b4ebbce8818f13953f17479493904c41b0d5d3bae92c367ef8f9e3d9f1 | 41f0daeec437498747fabf9fc2c46460118f839db6edcedaac6928db4a37ad22 |

</details>
