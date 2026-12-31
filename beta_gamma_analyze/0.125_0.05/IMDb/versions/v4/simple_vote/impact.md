# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6173 | 765 |
| LF 覆盖 | 11698 → 13212 | 1450 → 1635 |
| LF 新增 / 丢失覆盖 | 1516 / 2 | 185 / 0 |
| 聚合输出 | 11473 → 12807 | 1419 → 1583 |
| 新增 / 丢失输出 | 1590 / 256 | 197 / 33 |
| 预测变化样本 | 1873 | 231 |
| 类别翻转 | 27 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 590 → 1013 | 73 → 122 |
| 概率变化样本 | 2203 | 272 |
| 最大概率差的均值 | 0.047445 | 0.046962 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.76% | 56.60% |
| 全量 Macro-F1 | 64.49% | 69.29% |

验证集：修复 160 · 退化 14 · 新增误标 38


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_negative_recommendation | 175 | 17 |
| lf_neg_craft_criticism_balance | 3325 | 427 |
| lf_pos_subjective_enjoyment | 1425 | 181 |
| lf_neg_deflation_verdict | 1106 | 135 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8339848b2023d5101c4170694572d5fd2dadc5d32f9568385d4c31cb37a2bb16 | 2c537b3401cb3e60761f82da76f09ba01fdba38ccb9121676689d986daf86df7 |
| results/lf_votes.csv | f5e0db9309eed9b5d682e790995b2b6ef7eba8ae42eaec3d41c22c81c65db598 | 98e75c8af8da22719b671a4dc81fe5a03c9a98cb92b38fd9a09fe16f5f4d447f |
| simple_vote/weak_labels.csv | 07f3c34d415fe15d1d8193e6512458f86962d6447ad670138e8fc4850caa8f10 | 732c97aa6815a285d7d5f587388be5daf0174e6fbbc2d1ddb560674ece5286d3 |

</details>
