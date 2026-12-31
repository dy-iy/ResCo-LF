# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1083 | 110 |
| LF 覆盖 | 3032 → 3263 | 348 → 372 |
| LF 新增 / 丢失覆盖 | 231 / 0 | 24 / 0 |
| 聚合输出 | 3026 → 3255 | 348 → 372 |
| 新增 / 丢失输出 | 232 / 3 | 24 / 0 |
| 预测变化样本 | 235 | 24 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 17 → 23 | 1 → 1 |
| 概率变化样本 | 239 | 24 |
| 最大概率差的均值 | 0.025822 | 0.024000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.40% | 74.20% |
| 全量 Macro-F1 | 87.70% | 90.93% |

验证集：修复 24 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_lucky_premium_web | 206 | 27 |
| lf_ham_life_narrative_balance | 695 | 69 |
| lf_ham_chat_interjection | 263 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 22f8097726dc8d9bb33266c02d6285adc1f3ff2b1a2e9ee3a98df28cf3799655 | a8445bc76598b241c475795fd9a5a598f78775236bb5c8a2be38f704f3dfb876 |
| results/lf_votes.csv | 79f7adb8ccb31d29474d7968af2f344423e09f0d33f83584184dc0e43817c147 | c03de008762c2fbc34aa8e055642edf768cbdf3e8a822dff797880bb5db36f7f |
| simple_vote/weak_labels.csv | 4eb81b47064b284949166e7f30f7c4ed1201f5c763e548ecdeb87a41caec01ce | 8ae648f534fdf513603f2e6918db2f1eb72ce23393ec7704e5a243ba1a6df07b |

</details>
