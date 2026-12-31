# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 8879 | 1088 |
| LF 覆盖 | 10345 → 11698 | 1293 → 1450 |
| LF 新增 / 丢失覆盖 | 1796 / 443 | 218 / 61 |
| 聚合输出 | 10066 → 11473 | 1251 → 1419 |
| 新增 / 丢失输出 | 1966 / 559 | 243 / 75 |
| 预测变化样本 | 2611 | 332 |
| 类别翻转 | 86 | 14 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 590 | 72 → 73 |
| 概率变化样本 | 2824 | 358 |
| 最大概率差的均值 | 0.066433 | 0.068013 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.64% | 50.76% |
| 全量 Macro-F1 | 57.56% | 64.49% |

验证集：修复 215 · 退化 37 · 新增误标 42


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_tail | 1049 | 140 |
| lf_pos_quality_balance | 4566 | 535 |
| lf_neg_subtle_balance | 2287 | 294 |
| lf_neg_density_verdict | 1894 | 259 |
| lf_neg_avoid_pattern | 1265 | 160 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dddc221f58766f5cccc5e98f9c5c789043d2ee551012acb90a15780c8af4f88d | 8339848b2023d5101c4170694572d5fd2dadc5d32f9568385d4c31cb37a2bb16 |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | f5e0db9309eed9b5d682e790995b2b6ef7eba8ae42eaec3d41c22c81c65db598 |
| simple_vote/weak_labels.csv | 7f2c5be1d8d89ea10771fa9425182bf689439f7ecc389ce9cdb1f21ab9a501e9 | 07f3c34d415fe15d1d8193e6512458f86962d6447ad670138e8fc4850caa8f10 |

</details>
