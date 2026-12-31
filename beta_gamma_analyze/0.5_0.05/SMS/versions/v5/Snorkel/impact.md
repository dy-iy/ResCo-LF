# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1098 | 119 |
| LF 覆盖 | 2575 → 2875 | 308 → 337 |
| LF 新增 / 丢失覆盖 | 300 / 0 | 29 / 0 |
| 聚合输出 | 2575 → 2875 | 308 → 337 |
| 新增 / 丢失输出 | 300 / 0 | 29 / 0 |
| 预测变化样本 | 548 | 60 |
| 类别翻转 | 248 | 31 |
| 投票未变但聚合预测变化 | 170 | 21 |
| LF 冲突 | 32 → 38 | 1 → 1 |
| 概率变化样本 | 1734 | 214 |
| 最大概率差的均值 | 0.022681 | 0.023738 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.40% | 66.40% |
| 全量 Macro-F1 | 62.18% | 85.18% |

验证集：修复 60 · 退化 0 · 新增误标 0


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
| Snorkel/metrics.json | 08c8496651234c8b8b18f22369dd6be8bf7efa8de11fd42ea4e5c228ce995814 | 09c08b47b50d559ac99538182fff11b01fd2fdd560e9d037c415e8d32ac74c71 |
| results/lf_votes.csv | a1e57a72402274e423eb30f22c4e1ccfe6424af38dc3b995d5108330cf83d473 | 39273c2d75bb3a8e48c589fe7c39c17cf8f23d6331c115fd5aee63a235bcc55a |
| Snorkel/weak_labels.csv | 6496b97216e11378e0a9c83a039982a988e884f86c7a4eab1224f842a1ab04a3 | 013106f82c4c8439162b4370fe3eaf25e24ece9bb7eb20c1b6d25e3df35703e6 |

</details>
