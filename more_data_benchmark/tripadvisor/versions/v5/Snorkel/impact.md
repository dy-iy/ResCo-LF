# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 2572 | 366 |
| LF 覆盖 | 11550 → 11571 | 1690 → 1690 |
| LF 新增 / 丢失覆盖 | 43 / 22 | 2 / 2 |
| 聚合输出 | 11550 → 11571 | 1690 → 1690 |
| 新增 / 丢失输出 | 43 / 22 | 2 / 2 |
| 预测变化样本 | 120 | 15 |
| 类别翻转 | 55 | 11 |
| 投票未变但聚合预测变化 | 10 | 1 |
| LF 冲突 | 1631 → 1603 | 234 → 228 |
| 概率变化样本 | 1994 | 296 |
| 最大概率差的均值 | 0.007450 | 0.007568 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 85.85% | 86.23% |
| 全量 Macro-F1 | 82.81% | 83.55% |

验证集：修复 10 · 退化 3 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_booking_dispute | 372 | 55 |
| lf_pos_tail_verdict_mixed | 1654 | 227 |
| lf_neg_expectation_gap | 317 | 51 |
| lf_neg_service_food_failure | 480 | 76 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b1e5abeb42ff807d54c503d9cbc3fff04b989581b9121e4d2e49defdb200d381 | e3837bb2a533cc7afa7fb1c10fd85be13eaee223478bf2de8c8785d53f3450de |
| results/lf_votes.csv | f1efb739bc0e8262b38ca4d3e5d323e0cf9d9b87d486f28b228d715c9b4ca64d | 4526b81242a7183c04e0792df94bf72e9ec835c9fcf571a568a3c85c26ed01fe |
| Snorkel/weak_labels.csv | b5e5ca673d5212fde23db1d47c268d428ae18160510f4db5e664f98928ce90a7 | 8f764af519c8586b754fd1d7cba0a397a54cbb3629b3752518144e53563be797 |

</details>
