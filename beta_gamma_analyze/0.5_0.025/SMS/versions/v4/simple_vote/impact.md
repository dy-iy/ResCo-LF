# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1026 | 125 |
| LF 覆盖 | 2774 → 3032 | 314 → 348 |
| LF 新增 / 丢失覆盖 | 258 / 0 | 34 / 0 |
| 聚合输出 | 2767 → 3026 | 313 → 348 |
| 新增 / 丢失输出 | 260 / 1 | 35 / 0 |
| 预测变化样本 | 261 | 35 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 17 | 1 → 1 |
| 概率变化样本 | 263 | 35 |
| 最大概率差的均值 | 0.028367 | 0.034333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.40% | 69.40% |
| 全量 Macro-F1 | 83.62% | 87.70% |

验证集：修复 35 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 4d00af8e311eb514c12e24fea193934297336f6c9f318d7d362401a58ac3cb3d | 22f8097726dc8d9bb33266c02d6285adc1f3ff2b1a2e9ee3a98df28cf3799655 |
| results/lf_votes.csv | d00b96cbe8ce402bb8d065a6015a8f997758387e6da48fb18b6a9031c36ddcc2 | 79f7adb8ccb31d29474d7968af2f344423e09f0d33f83584184dc0e43817c147 |
| simple_vote/weak_labels.csv | c4ea38fce1a79eb083d5c8fc26157fb320e5b3ef6c2c31ff658935f1a9c4aaad | 4eb81b47064b284949166e7f30f7c4ed1201f5c763e548ecdeb87a41caec01ce |

</details>
