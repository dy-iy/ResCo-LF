# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1190 | 173 |
| LF 覆盖 | 11038 → 11089 | 1607 → 1607 |
| LF 新增 / 丢失覆盖 | 174 / 123 | 25 / 25 |
| 聚合输出 | 11038 → 11089 | 1607 → 1607 |
| 新增 / 丢失输出 | 174 / 123 | 25 / 25 |
| 预测变化样本 | 412 | 71 |
| 类别翻转 | 115 | 21 |
| 投票未变但聚合预测变化 | 23 | 4 |
| LF 冲突 | 889 → 949 | 134 → 138 |
| 概率变化样本 | 6286 | 929 |
| 最大概率差的均值 | 0.014541 | 0.017740 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.02% | 81.91% |
| 全量 Macro-F1 | 81.89% | 82.53% |

验证集：修复 29 · 退化 31 · 新增误标 17


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_net | 429 | 66 |
| lf_lb_neg_disappointment_tail | 448 | 72 |
| lf_structural_negative_warning | 229 | 34 |
| lf_lb_neg_booking_value_tail | 72 | 10 |
| lf_neg_pattern_expectation_mismatch | 166 | 17 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3d95514534326e1b26cbc7a4e2ce5c1ea2d7dca615d57586217c34d37f2d6255 | 90989f73448f572a5da94e9b1b617da5ea73def36981c7575f810b0b29234586 |
| results/lf_votes.csv | 2d0a96e8a3177b935d07bf21f980fa3922e898b6f90d9b9c25118396f16775a5 | 2da120d1dc9b5ea573f35dbc2085e2cc1a19a9a543d7a3797c553804fb54c002 |
| Snorkel/weak_labels.csv | 2b80ed366e7c9199928987799fdc8cf0d71504e4a9f1834c88b096d18936ceb8 | c5d8e7fb500abf9d8e31ec2888f589a157d485f2367686856d1a57e7a25c97b5 |

</details>
