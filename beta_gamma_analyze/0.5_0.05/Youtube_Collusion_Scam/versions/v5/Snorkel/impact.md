# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 429 | 159 |
| LF 覆盖 | 693 → 761 | 231 → 243 |
| LF 新增 / 丢失覆盖 | 89 / 21 | 18 / 6 |
| 聚合输出 | 693 → 761 | 231 → 243 |
| 新增 / 丢失输出 | 89 / 21 | 18 / 6 |
| 预测变化样本 | 114 | 27 |
| 类别翻转 | 4 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 8 | 5 → 4 |
| 概率变化样本 | 524 | 161 |
| 最大概率差的均值 | 0.045472 | 0.045446 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 73.38% | 77.92% |
| 全量 Macro-F1 | 84.31% | 87.42% |

验证集：修复 19 · 退化 5 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_peer_disagreement_market_thread | 148 | 66 |
| lf_struct_derision_debate_no_pitch | 134 | 47 |
| lf_lb_staking_wallet_mechanics | 96 | 60 |
| lf_lb_recovery_referral_chain | 132 | 39 |
| lf_struct_obfuscated_digits_contact | 68 | 31 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | abc9c2df061644fb1d1d8285195d843c6428fe03805f6e037f7fcbe16aa811f1 | 9c7cbc49d5d1f21473e5cdec29959d4c4e928f98387ddb94078179e0f44c8ef1 |
| results/lf_votes.csv | 628b2ceab1e5e133f4e97ace6e622c11e6290e57c1a6eb06a2c145f897be758e | 3e0cc7f682ce3030f269154bc14e0f4ea1cd95c878dd23150f355a3a94268b85 |
| Snorkel/weak_labels.csv | 7355b9809ddaa497c40e46c72249fd39e4c61a4e14e9cb383fedf43f6106ffb5 | 1689ce77ddce2748461488312683a25aa773d5c7e5d17184a8db4b382e57f679 |

</details>
