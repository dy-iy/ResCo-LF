# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4163 | 488 |
| LF 覆盖 | 13212 → 13852 | 1635 → 1710 |
| LF 新增 / 丢失覆盖 | 674 / 34 | 78 / 3 |
| 聚合输出 | 13212 → 13852 | 1635 → 1710 |
| 新增 / 丢失输出 | 674 / 34 | 78 / 3 |
| 预测变化样本 | 750 | 82 |
| 类别翻转 | 42 | 1 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 1013 → 1389 | 122 → 164 |
| 概率变化样本 | 9522 | 1140 |
| 最大概率差的均值 | 0.018197 | 0.015331 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.40% | 59.88% |
| 全量 Macro-F1 | 69.41% | 71.10% |

验证集：修复 64 · 退化 2 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_subtle_balance | 674 | 75 |
| lf_pos_fan_recommend | 1845 | 215 |
| lf_neg_only_good_concession | 195 | 26 |
| lf_pos_nostalgia_warmth | 1395 | 160 |
| lf_neg_wasted_potential_balance | 364 | 48 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 019afee7eec6c89902a7676d3f0eaafea7425bd5ceb9f1dc74cc446ada8c6f96 | aaae5ed5f38053dda95bb04587a3a61fcc59ff30c0addd7670d5a3bf01ce517d |
| results/lf_votes.csv | 98e75c8af8da22719b671a4dc81fe5a03c9a98cb92b38fd9a09fe16f5f4d447f | bab957c24ffd56c38d7224e13fca849af78f96bb004931dfdc0b27822f87dcaf |
| Snorkel/weak_labels.csv | f9bb77b00baaff036b57f2c0d4200269647cd554e0ca84de106d29d66d824fae | e64abe574ec1f9cd4bca15df558b797e64cfb85d2bc0124987a36279afc00b64 |

</details>
