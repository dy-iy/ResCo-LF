# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4684 | 630 |
| LF 覆盖 | 24301 → 24575 | 3105 → 3148 |
| LF 新增 / 丢失覆盖 | 327 / 53 | 51 / 8 |
| 聚合输出 | 24301 → 24575 | 3105 → 3148 |
| 新增 / 丢失输出 | 327 / 53 | 51 / 8 |
| 预测变化样本 | 1011 | 135 |
| 类别翻转 | 631 | 76 |
| 投票未变但聚合预测变化 | 159 | 17 |
| LF 冲突 | 4351 → 4442 | 588 → 589 |
| 概率变化样本 | 20114 | 2628 |
| 最大概率差的均值 | 0.034833 | 0.035994 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.76% | 71.29% |
| 全量 Macro-F1 | 76.18% | 77.65% |

验证集：修复 90 · 退化 32 · 新增误标 37


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_endweighted_lex | 611 | 80 |
| lf_neg_wont_return | 2001 | 272 |
| lf_neg_wait_narrative | 1567 | 200 |
| lf_neg_closed_business | 640 | 101 |
| lf_neg_contrast_lex | 917 | 121 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3cf2a62aa82adf98d2cd89f4c751be0b55fe4b43e170cb1316a50127371dec46 | 9d79e43feb1d2418b49b34fae7e899d8accb1f5a3eba5c385fb87963f5950b3e |
| results/lf_votes.csv | 33d9cc216f18a121be9ca24c6758cdb8e4d5ba5d2b76a5e4bbd7b8e6669e6117 | 245bf3f5c36e6cc84e9044afcfb67515c3873134ae3754853d9085409b244c3c |
| Snorkel/weak_labels.csv | 219ddd9817e57b2025ce96a7f40cb4b9af9f74e7eb3436aca850a090c4715a61 | eba54bbcd65aa9e01e7a112f17c833b434b9d470ffec33ac8c863b5cb578e1d1 |

</details>
