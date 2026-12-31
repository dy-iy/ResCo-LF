# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 607 | 72 |
| LF 覆盖 | 7496 → 7684 | 1035 → 1053 |
| LF 新增 / 丢失覆盖 | 190 / 2 | 19 / 1 |
| 聚合输出 | 7496 → 7684 | 1035 → 1053 |
| 新增 / 丢失输出 | 190 / 2 | 19 / 1 |
| 预测变化样本 | 195 | 20 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 49 | 3 → 4 |
| 概率变化样本 | 6511 | 844 |
| 最大概率差的均值 | 0.000701 | 0.000617 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.86% | 64.98% |
| 全量 Macro-F1 | 70.83% | 71.26% |

验证集：修复 19 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_ownership_device_nonspam | 229 | 31 |
| lf_explanatory_negation_reply | 132 | 16 |
| lf_hypothetical_ownership_question | 121 | 17 |
| lf_comparative_stance_nonspam | 134 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b9a1fcba09a4cebcfb31278ccf6c32558e063aae46bdf3463abcfcbec7f582e6 | 4e9f5d00f1b0e93129aa717c0e7e678d00288f53c239b40e0bae4da506bc56d0 |
| results/lf_votes.csv | a360400bfe5f19939faabefc6f21303260ce5d3697bd161b7fc908b08bd540ab | 15b69cee56528b7599ddc49e0fe4e330c4248a7a4c64acd84938cd235e8f4d7c |
| Snorkel/weak_labels.csv | b5acf9ad0884fc7b82d822be9ec14dd8b4b43693bab987545c3be73509f52235 | 9753922afd712db29cce4c4598b40ae8105902467e6576d0be2d8964e6a31a6b |

</details>
