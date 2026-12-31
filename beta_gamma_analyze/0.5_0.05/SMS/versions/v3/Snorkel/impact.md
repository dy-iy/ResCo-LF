# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1279 | 146 |
| LF 覆盖 | 1609 → 2345 | 193 → 273 |
| LF 新增 / 丢失覆盖 | 736 / 0 | 80 / 0 |
| 聚合输出 | 1609 → 2345 | 193 → 273 |
| 新增 / 丢失输出 | 736 / 0 | 80 / 0 |
| 预测变化样本 | 741 | 80 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 27 | 1 → 1 |
| 概率变化样本 | 2115 | 248 |
| 最大概率差的均值 | 0.023505 | 0.023725 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 48.00% |
| 全量 Macro-F1 | 48.78% | 59.26% |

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
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | 9ba9746fb6ec0206d98d3f1e55e3c3468a721c4c453be69936fe0096b3b0cf62 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | 691c63c13ceb4eb662f338ccd7e99e92d283e2d25e53872c5638ac063bb24fa0 |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | 24db9ed52f8e004bd5caf03447a0318588aff41d9ba841aa8a18eaa3ff43a87b |

</details>
