# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1637 | 185 |
| LF 覆盖 | 1609 → 2531 | 193 → 299 |
| LF 新增 / 丢失覆盖 | 922 / 0 | 106 / 0 |
| 聚合输出 | 1609 → 2531 | 193 → 299 |
| 新增 / 丢失输出 | 922 / 0 | 106 / 0 |
| 预测变化样本 | 1190 | 137 |
| 类别翻转 | 268 | 31 |
| 投票未变但聚合预测变化 | 91 | 10 |
| LF 冲突 | 15 → 15 | 1 → 1 |
| 概率变化样本 | 2301 | 274 |
| 最大概率差的均值 | 0.061864 | 0.070586 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 59.20% |
| 全量 Macro-F1 | 48.78% | 82.69% |

验证集：修复 136 · 退化 0 · 新增误标 1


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
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | f7d7041076e2f419cd99d21fb78261248b12dddf605685b417412e9314564844 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | fd4987e54683a42acc990c53e09fff59f0230e491f3b9a02d08f5a9cc9e35695 |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | 429b97131288172fac805c716907eab3645c15d96e632a2f94a9cefdbf1977ec |

</details>
