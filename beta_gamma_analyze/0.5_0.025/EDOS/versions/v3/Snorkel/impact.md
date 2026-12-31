# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 829 | 130 |
| LF 覆盖 | 1692 → 2384 | 259 → 365 |
| LF 新增 / 丢失覆盖 | 708 / 16 | 110 / 4 |
| 聚合输出 | 1692 → 2384 | 259 → 365 |
| 新增 / 丢失输出 | 708 / 16 | 110 / 4 |
| 预测变化样本 | 731 | 114 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 23 | 1 → 3 |
| 概率变化样本 | 2399 | 369 |
| 最大概率差的均值 | 0.009430 | 0.010054 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 13.85% |
| 全量 Macro-F1 | 12.05% | 15.69% |

验证集：修复 78 · 退化 1 · 新增误标 32


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_gender_roles | 3 | 0 |
| lf_not_sexist_url_gender_no_insult | 24 | 5 |
| lf_new_sexist_violent_hostility | 117 | 24 |
| lf_new_sexist_women_generalized_neg | 8 | 5 |
| lf_new_not_sexist_dating_advice | 679 | 97 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | 6e89b6799e6ac03836f567cb1dd874ef18ca701d06b2a386f89ad8c92bc3e209 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 93ce2b6ecef92c3207482767cf1eb1f11eae105f0711b7651a8bf24ec8660fc7 |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | 70cd10b04dd5eb7bc039b37e29fe83382ce1a84b1b80096fc1d5ce5172f46aa7 |

</details>
