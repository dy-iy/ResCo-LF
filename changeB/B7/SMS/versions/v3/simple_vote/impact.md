# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1020 | 121 |
| LF 覆盖 | 1609 → 2051 | 193 → 250 |
| LF 新增 / 丢失覆盖 | 442 / 0 | 57 / 0 |
| 聚合输出 | 1603 → 2033 | 192 → 249 |
| 新增 / 丢失输出 | 441 / 11 | 58 / 1 |
| 预测变化样本 | 452 | 59 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 33 | 1 → 2 |
| 概率变化样本 | 460 | 59 |
| 最大概率差的均值 | 0.049333 | 0.058333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 49.20% |
| 全量 Macro-F1 | 69.29% | 76.21% |

验证集：修复 56 · 退化 1 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_informal_discourse_ham | 428 | 59 |
| lf_premium_chat_spam | 315 | 31 |
| lf_placeholder_chat_ham | 184 | 19 |
| lf_apology_personal_ham | 168 | 22 |
| lf_billing_charge_spam | 55 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | 7df4b289c2fe55fdfaa2eba1e0a14c175bbf30c3e83b69c34b4130c9f7cfa884 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | a9608f86fddd23eae27e64c58fe9efd3474475d94e6e71a167ca20f46a11cafc |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | acf2937aad3cb21fb06c58da39f04316064578931ed287ccd3a069376feefef0 |

</details>
