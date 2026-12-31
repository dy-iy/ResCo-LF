# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 840 | 119 |
| LF 覆盖 | 466 → 1123 | 64 → 153 |
| LF 新增 / 丢失覆盖 | 658 / 1 | 93 / 4 |
| 聚合输出 | 466 → 1123 | 64 → 153 |
| 新增 / 丢失输出 | 658 / 1 | 93 / 4 |
| 预测变化样本 | 688 | 103 |
| 类别翻转 | 29 | 6 |
| 投票未变但聚合预测变化 | 12 | 3 |
| LF 冲突 | 4 → 18 | 1 → 1 |
| 概率变化样本 | 1032 | 147 |
| 最大概率差的均值 | 0.152908 | 0.167918 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 20.00% | 49.62% |
| 全量 Macro-F1 | 32.16% | 61.68% |

验证集：修复 80 · 退化 3 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_nonsexist_womens_day | 46 | 8 |
| lf_nonsexist_no_women_day_tags | 6 | 6 |
| lf_nonsexist_no_gender_cues | 451 | 60 |
| lf_sexist_gender_neg_balance | 332 | 48 |
| lf_sexist_callme_disclaimer | 42 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 03b9aebde5fe3142827ad13344572ddad0a077239d0297562ab827df831ea2e1 | a8a304b3b3c2e9d7f2e509005b3cc693ed9362a28105c9936b9b881427f74ca0 |
| results/lf_votes.csv | be115c110312437c9ace42a4531d73cc998bd105900e3a60312c7705f67c4847 | b82fc456946d03b12d343b1e2d40f151e0c040a124cf167dbb2d5b71c443456b |
| Snorkel/weak_labels.csv | eb447d3baa80c15bb05cfeddf5880ac7a474e7a0606a441435e38c06a9ab54dc | 97ecc97195b73b957de9aec1d5ef4aeadaa1b6bc957536b905867dc3441d4230 |

</details>
