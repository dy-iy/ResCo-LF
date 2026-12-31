# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6173 | 765 |
| LF 覆盖 | 11698 → 13212 | 1450 → 1635 |
| LF 新增 / 丢失覆盖 | 1516 / 2 | 185 / 0 |
| 聚合输出 | 11698 → 13212 | 1450 → 1635 |
| 新增 / 丢失输出 | 1516 / 2 | 185 / 0 |
| 预测变化样本 | 1876 | 232 |
| 类别翻转 | 358 | 47 |
| 投票未变但聚合预测变化 | 46 | 8 |
| LF 冲突 | 590 → 1013 | 73 → 122 |
| 概率变化样本 | 10068 | 1214 |
| 最大概率差的均值 | 0.058631 | 0.058357 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 51.72% | 57.40% |
| 全量 Macro-F1 | 65.24% | 69.41% |

验证集：修复 168 · 退化 26 · 新增误标 64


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
| Snorkel/metrics.json | a1cebadb7fc269705dce38d4c2321ca0e7defa8dd59091f9e5279dcc7a62dfed | 019afee7eec6c89902a7676d3f0eaafea7425bd5ceb9f1dc74cc446ada8c6f96 |
| results/lf_votes.csv | f5e0db9309eed9b5d682e790995b2b6ef7eba8ae42eaec3d41c22c81c65db598 | 98e75c8af8da22719b671a4dc81fe5a03c9a98cb92b38fd9a09fe16f5f4d447f |
| Snorkel/weak_labels.csv | ff9508dbf1bb8e85e9b52a43ca87b8ca157c0c0596d199705fff6b3231645649 | f9bb77b00baaff036b57f2c0d4200269647cd554e0ca84de106d29d66d824fae |

</details>
