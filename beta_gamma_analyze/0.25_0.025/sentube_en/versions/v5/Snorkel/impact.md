# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1445 | 267 |
| LF 覆盖 | 6357 → 6891 | 912 → 1001 |
| LF 新增 / 丢失覆盖 | 537 / 3 | 90 / 1 |
| 聚合输出 | 6357 → 6891 | 912 → 1001 |
| 新增 / 丢失输出 | 537 / 3 | 90 / 1 |
| 预测变化样本 | 545 | 92 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 3 | 1 |
| LF 冲突 | 58 → 57 | 3 → 2 |
| 概率变化样本 | 3147 | 479 |
| 最大概率差的均值 | 0.001210 | 0.001399 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.74% | 61.36% |
| 全量 Macro-F1 | 53.75% | 58.04% |

验证集：修复 91 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_vehicle_action_query_non_spam | 472 | 136 |
| lf_timestamp_nav_non_spam | 342 | 58 |
| lf_device_compare_non_spam | 308 | 27 |
| lf_auto_praise_non_spam | 533 | 81 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 127f3636374d98100ab5cbcb68a058f892026c9b6b7027b0dd51567b4792efa9 | 5c39ea079bcc0b6df5b785879164ce9ef6e9c0a79a58955fecb425738b4f1f7f |
| results/lf_votes.csv | 934c76851ffaf6b344949507243ab2b7bb18cb59cf8460bfa4ee0ae4e984623c | 859f2d199853ed8aa0809689c71feec034cb1e607d726381c14c38e14b0b2f32 |
| Snorkel/weak_labels.csv | c9e9f67bfe42debc6a6f1c8e32b2b8db5fb8bb9df0c6d5894971325f1fbec450 | 31482da56a4352093e9df339f890b3744037200442383e3b0a13e6ecbe49d88b |

</details>
