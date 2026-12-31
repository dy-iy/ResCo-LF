# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 12929 | 1616 |
| LF 覆盖 | 14643 → 16591 | 1830 → 2067 |
| LF 新增 / 丢失覆盖 | 1954 / 6 | 238 / 1 |
| 聚合输出 | 14643 → 16591 | 1830 → 2067 |
| 新增 / 丢失输出 | 1954 / 6 | 238 / 1 |
| 预测变化样本 | 2533 | 307 |
| 类别翻转 | 573 | 68 |
| 投票未变但聚合预测变化 | 105 | 9 |
| LF 冲突 | 1249 → 2307 | 167 → 292 |
| 概率变化样本 | 12442 | 1530 |
| 最大概率差的均值 | 0.068680 | 0.066027 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.92% | 69.32% |
| 全量 Macro-F1 | 72.66% | 75.89% |

验证集：修复 197 · 退化 37 · 新增误标 109


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_verdict_phrase | 234 | 24 |
| lf_neg_defect_balance | 3236 | 448 |
| lf_neg_avoid_waste_pattern | 698 | 97 |
| lf_pos_craft_balance | 9238 | 1122 |
| lf_neg_firstperson_tail_balance | 2386 | 333 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a365bc04fcb9430c61a4cc3d4937949261abcb46f65177d389db9721f11fc622 | f0375805de33497168e8d8a2b1c03bcb8b70707079002753486d528fb3834efd |
| results/lf_votes.csv | d522eb95e8302476d101866facd329f350a0d7a8f48ccd2253bec391f3cdbfd9 | 22f64df2c8f6494a194854e4a33e51e5eeb432bc9a01b42a7576d98ae39a990b |
| Snorkel/weak_labels.csv | 5d05e6ecb5e4f25c50695bad374169882c588422b25bcb00bc7663f0fc325a83 | 05786d785a9c59a0c7cbca108e13398557e525160adaf64ed41fdd5adc06aeb0 |

</details>
