# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 318 | 94 |
| LF 覆盖 | 872 → 890 | 257 → 265 |
| LF 新增 / 丢失覆盖 | 18 / 0 | 9 / 1 |
| 聚合输出 | 872 → 890 | 257 → 265 |
| 新增 / 丢失输出 | 18 / 0 | 9 / 1 |
| 预测变化样本 | 29 | 13 |
| 类别翻转 | 11 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 108 → 106 | 29 → 31 |
| 概率变化样本 | 586 | 165 |
| 最大概率差的均值 | 0.019360 | 0.023256 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 80.52% | 84.09% |
| 全量 Macro-F1 | 88.29% | 90.87% |

验证集：修复 12 · 退化 1 · 新增误标 0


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
| Snorkel/metrics.json | 093bf1906441cb773442de48e408278db22a2fe78e3806bb3dbbe8b4d30ce0d0 | 51654f93b4db3422e8e7a6bb04627c3b6c82957e92a1d01d2d21693a6f6bac44 |
| results/lf_votes.csv | ef6dd8c50d045b0ae6ccfdcfc8dbb639ecb45bf5e075482d2c86ccd7de3d0644 | 728da07cf462fec494b52f156d9fed5f243cb73392e83bb94b488ce140bbd8e6 |
| Snorkel/weak_labels.csv | c498b331cf090147aef8a882a527b28051c6e2b0ba071617a71cd848eb54a5cd | 69117135aa3ba1958c00b8ce2700a2879cbee2d2a27bc7052dd382fcd4d91ad4 |

</details>
