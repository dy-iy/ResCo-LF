# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 318 | 94 |
| LF 覆盖 | 872 → 890 | 257 → 265 |
| LF 新增 / 丢失覆盖 | 18 / 0 | 9 / 1 |
| 聚合输出 | 830 → 862 | 250 → 258 |
| 新增 / 丢失输出 | 35 / 3 | 11 / 3 |
| 预测变化样本 | 39 | 14 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 108 → 106 | 29 → 31 |
| 概率变化样本 | 89 | 30 |
| 最大概率差的均值 | 0.017106 | 0.024991 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.87% | 83.12% |
| 全量 Macro-F1 | 88.58% | 90.86% |

验证集：修复 11 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ordinary_market_qa_no_pitch | 29 | 12 |
| lf_forum_altcoin_allocation_balance | 106 | 35 |
| lf_obfuscated_contact_pitch | 16 | 4 |
| lf_platform_kyc_staking_thread | 29 | 12 |
| lf_seeker_echo_with_promoter | 175 | 44 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 377aa78fceed6a8729bfbafe79b15af6fe84cd77ff74da3d1de6dfd9d7ddbcee | 910a5b4543a26e47c331e64279ebb66ad2b7255d4da632d8c083e1357c5c711f |
| results/lf_votes.csv | ef6dd8c50d045b0ae6ccfdcfc8dbb639ecb45bf5e075482d2c86ccd7de3d0644 | 728da07cf462fec494b52f156d9fed5f243cb73392e83bb94b488ce140bbd8e6 |
| simple_vote/weak_labels.csv | 43cd11bf915eaf4bd945b732d6537a4532f698d738e58472ac3f568aef6dfbfc | 3a35023484bc3506e98c5d9dd2f0c4ec13db2b88d6d78420fc8a52fc139f12ba |

</details>
