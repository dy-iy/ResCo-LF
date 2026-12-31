# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1637 | 185 |
| LF 覆盖 | 1609 → 2531 | 193 → 299 |
| LF 新增 / 丢失覆盖 | 922 / 0 | 106 / 0 |
| 聚合输出 | 1603 → 2527 | 192 → 299 |
| 新增 / 丢失输出 | 924 / 0 | 107 / 0 |
| 预测变化样本 | 924 | 107 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 15 | 1 → 1 |
| 概率变化样本 | 925 | 107 |
| 最大概率差的均值 | 0.100944 | 0.106333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 59.40% |
| 全量 Macro-F1 | 69.29% | 83.15% |

验证集：修复 106 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_short_ack_confirm | 572 | 71 |
| lf_spam_premium_or_ringtone | 345 | 42 |
| lf_ham_casual_first_person | 597 | 63 |
| lf_ham_placeholder_ctx | 196 | 20 |
| lf_ham_know_question | 87 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | be8b68b2a83bbf04d7f54ed0ca65220ea41fa88983915edc1cc2cd324592f996 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | fd4987e54683a42acc990c53e09fff59f0230e491f3b9a02d08f5a9cc9e35695 |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | b5b084bda31b3201aedccd1472497f220d4e54f650bbac552a4475a345ee317e |

</details>
