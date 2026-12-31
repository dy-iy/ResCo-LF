# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 474 | 33 |
| LF 覆盖 | 1007 → 1105 | 83 → 94 |
| LF 新增 / 丢失覆盖 | 98 / 0 | 11 / 0 |
| 聚合输出 | 1007 → 1105 | 83 → 94 |
| 新增 / 丢失输出 | 98 / 0 | 11 / 0 |
| 预测变化样本 | 268 | 18 |
| 类别翻转 | 170 | 7 |
| 投票未变但聚合预测变化 | 160 | 3 |
| LF 冲突 | 21 → 31 | 4 → 4 |
| 概率变化样本 | 1062 | 83 |
| 最大概率差的均值 | 0.104996 | 0.129157 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.67% | 75.00% |
| 全量 Macro-F1 | 71.87% | 84.24% |

验证集：修复 17 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_lexicon_balance | 426 | 30 |
| lf_soft_like_request_spam | 95 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 79e4cb52d69d3a3b2fea56fa35bf7f01e7f40cea120bb6eca33f04a610259ae0 | 32a1c7cff25c7e37bd733a90a23085086f8fd73b1a1bd8801ec2bde51dd0564e |
| results/lf_votes.csv | ef99e3ddb59ef4d8a406dac572d54a88baecd43339f0e6c4af801845aba2aecf | 4d0f517c0c9b6fc112cfd405a1731c637ace41990c0a7c5db9cbc54bad4ae119 |
| Snorkel/weak_labels.csv | cd6b78907750ffdb7e94560371027ce3789c458b3b5e8cffe09d9df4264f5cde | e735ad12dd08aea4fc04eb0a4a950127c1b5347ffe990f57a573c3ae81e18a5c |

</details>
