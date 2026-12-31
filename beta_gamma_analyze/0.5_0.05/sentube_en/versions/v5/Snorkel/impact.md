# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 3334 | 501 |
| LF 覆盖 | 7496 → 8756 | 1035 → 1246 |
| LF 新增 / 丢失覆盖 | 1262 / 2 | 212 / 1 |
| 聚合输出 | 7496 → 8756 | 1035 → 1246 |
| 新增 / 丢失输出 | 1262 / 2 | 212 / 1 |
| 预测变化样本 | 1267 | 213 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 53 | 3 → 7 |
| 概率变化样本 | 7961 | 1138 |
| 最大概率差的均值 | 0.003914 | 0.004995 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.86% | 77.03% |
| 全量 Macro-F1 | 70.83% | 75.44% |

验证集：修复 212 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_product_anchor_nonpromo | 3327 | 499 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b9a1fcba09a4cebcfb31278ccf6c32558e063aae46bdf3463abcfcbec7f582e6 | eae8c77562c684ee70b604a451b21a73de3e7dfee4b196cfcaff4c2b0cb3a99f |
| results/lf_votes.csv | a360400bfe5f19939faabefc6f21303260ce5d3697bd161b7fc908b08bd540ab | 56e6d371643f9d3bdb26b28cd3fc590554a117ca166a6295d86a6c01a9278357 |
| Snorkel/weak_labels.csv | b5acf9ad0884fc7b82d822be9ec14dd8b4b43693bab987545c3be73509f52235 | b2eb33aeba4b4a7be2ed83ef2036de361ef71042035faff8bf42bd477e4464bf |

</details>
