# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1098 | 119 |
| LF 覆盖 | 2575 → 2875 | 308 → 337 |
| LF 新增 / 丢失覆盖 | 300 / 0 | 29 / 0 |
| 聚合输出 | 2558 → 2855 | 308 → 337 |
| 新增 / 丢失输出 | 303 / 6 | 29 / 0 |
| 预测变化样本 | 309 | 29 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 32 → 38 | 1 → 1 |
| 概率变化样本 | 315 | 29 |
| 最大概率差的均值 | 0.033651 | 0.029000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.40% | 67.20% |
| 全量 Macro-F1 | 84.16% | 87.09% |

验证集：修复 29 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_informal_laughter_ham | 305 | 28 |
| lf_promo_density_spam | 203 | 23 |
| lf_personal_narrative_ham | 511 | 63 |
| lf_apology_plan_ham | 157 | 16 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 60d07e296dad4858dc92f8cce5ee319691c1c0ce1e519a35dd812c562a0c508b | 681c08edffd11a5454d8e5d0b8b4121b874c29816a36eebc8f340669d6275a6e |
| results/lf_votes.csv | a1e57a72402274e423eb30f22c4e1ccfe6424af38dc3b995d5108330cf83d473 | 39273c2d75bb3a8e48c589fe7c39c17cf8f23d6331c115fd5aee63a235bcc55a |
| simple_vote/weak_labels.csv | 8f381fa71e4323dd7896bd39eb7316189e912623b035432b44688cb16c47364b | 47197917290d45aebcdd1954b0fee217111879b631562aea9ecda013453bc1de |

</details>
