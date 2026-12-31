# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1813 | 282 |
| LF 覆盖 | 3866 → 5023 | 549 → 733 |
| LF 新增 / 丢失覆盖 | 1159 / 2 | 185 / 1 |
| 聚合输出 | 3866 → 5023 | 549 → 733 |
| 新增 / 丢失输出 | 1159 / 2 | 185 / 1 |
| 预测变化样本 | 1187 | 191 |
| 类别翻转 | 26 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 9 | 1 → 0 |
| 概率变化样本 | 2294 | 360 |
| 最大概率差的均值 | 0.004058 | 0.005045 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.40% | 44.94% |
| 全量 Macro-F1 | 42.95% | 58.18% |

验证集：修复 186 · 退化 1 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_channel_promotion | 7 | 2 |
| lf_obfuscated_link_spam | 52 | 9 |
| lf_laughter_informal_non_spam | 1363 | 229 |
| lf_spec_correction_non_spam | 331 | 35 |
| lf_first_person_conditional_non_spam | 106 | 18 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3c5c7602b782f1bbca14c30f2e61aeb7220ab1efd073210ce1160d984a87bc60 | 18af894d667f15eed506191738de4b09c30256f283e7c8eb412cc90825fb3007 |
| results/lf_votes.csv | ba24041edb042241ef01af6911b2d9e431512542c4eae5605042c3f1a75d7727 | 4a6e873709415f735e114545ebffa8c028da8a1110de9cec9bf7eb30d7211728 |
| Snorkel/weak_labels.csv | 3183cfcbce1604bdcaa58b8ef4e8957d5247f9d00bceaeb935e283762a7e2e06 | 775c722220ee6c0c187cff2b39bb46bcb14207b8452095534737a47644498ee8 |

</details>
