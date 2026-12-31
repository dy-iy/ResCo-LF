# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1026 | 125 |
| LF 覆盖 | 2774 → 3032 | 314 → 348 |
| LF 新增 / 丢失覆盖 | 258 / 0 | 34 / 0 |
| 聚合输出 | 2774 → 3032 | 314 → 348 |
| 新增 / 丢失输出 | 258 / 0 | 34 / 0 |
| 预测变化样本 | 258 | 34 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 17 | 1 → 1 |
| 概率变化样本 | 1424 | 174 |
| 最大概率差的均值 | 0.011504 | 0.014298 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.40% | 69.20% |
| 全量 Macro-F1 | 83.57% | 87.22% |

验证集：修复 34 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_premium_sexual_number_spam | 49 | 5 |
| lf_personal_affection_balance_ham | 229 | 38 |
| lf_status_plan_ham | 561 | 63 |
| lf_informal_chat_access_ham | 201 | 20 |
| lf_emotional_support_ham | 137 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0edfdfd297aaf879957272d5c9046c93216e4e869b2c574aec6112c295f31954 | d38a94fbbae269f4e6317189da934d2d7076f2a23d739e3b814f6836c7a27d5a |
| results/lf_votes.csv | d00b96cbe8ce402bb8d065a6015a8f997758387e6da48fb18b6a9031c36ddcc2 | 79f7adb8ccb31d29474d7968af2f344423e09f0d33f83584184dc0e43817c147 |
| Snorkel/weak_labels.csv | 3423f6a4dd9b53e2a9aa57c6856b0596427840dd4375a32c422a8b42689a871c | b5c416965501f54578445ecad31c9813c91c04a833f7da91e17f9e481651ce40 |

</details>
