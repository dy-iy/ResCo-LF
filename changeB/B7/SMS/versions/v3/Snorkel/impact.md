# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1020 | 121 |
| LF 覆盖 | 1609 → 2051 | 193 → 250 |
| LF 新增 / 丢失覆盖 | 442 / 0 | 57 / 0 |
| 聚合输出 | 1609 → 2051 | 193 → 250 |
| 新增 / 丢失输出 | 442 / 0 | 57 / 0 |
| 预测变化样本 | 710 | 89 |
| 类别翻转 | 268 | 32 |
| 投票未变但聚合预测变化 | 85 | 15 |
| LF 冲突 | 15 → 33 | 1 → 2 |
| 概率变化样本 | 1825 | 225 |
| 最大概率差的均值 | 0.046746 | 0.050839 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 49.00% |
| 全量 Macro-F1 | 48.78% | 75.67% |

验证集：修复 86 · 退化 1 · 新增误标 3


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
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | 5624af7354a4bbd783233057937b42c8d449588e7d9f141ce89dffc699c5c63c |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | a9608f86fddd23eae27e64c58fe9efd3474475d94e6e71a167ca20f46a11cafc |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | fb075845b70c00bf475b408b8917dfd87d1ae80bc394fcb0e754f195ca1d0c2c |

</details>
