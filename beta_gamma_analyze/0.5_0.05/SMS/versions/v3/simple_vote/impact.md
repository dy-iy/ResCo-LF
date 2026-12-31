# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1279 | 146 |
| LF 覆盖 | 1609 → 2345 | 193 → 273 |
| LF 新增 / 丢失覆盖 | 736 / 0 | 80 / 0 |
| 聚合输出 | 1603 → 2329 | 192 → 272 |
| 新增 / 丢失输出 | 737 / 11 | 80 / 0 |
| 预测变化样本 | 748 | 80 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 27 | 1 → 1 |
| 概率变化样本 | 749 | 80 |
| 最大概率差的均值 | 0.081820 | 0.080000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 54.20% |
| 全量 Macro-F1 | 69.29% | 79.31% |

验证集：修复 80 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_casual_ack_ham | 550 | 70 |
| lf_billing_msg_spam | 9 | 2 |
| lf_placeholder_num_ham | 188 | 21 |
| lf_first_person_casual_ham | 576 | 64 |
| lf_personal_routine_ham | 192 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | caab687486a93f708d99475c11e076af8eb4e784dd63baf7c740c4b7b41562ea |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | 691c63c13ceb4eb662f338ccd7e99e92d283e2d25e53872c5638ac063bb24fa0 |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | bd713104c8788d0dc9a1eb6471efda41bef7b71fc1e9851d4eae8742642113b6 |

</details>
