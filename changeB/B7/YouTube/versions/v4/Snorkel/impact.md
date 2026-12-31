# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 161 | 15 |
| LF 覆盖 | 913 → 939 | 80 → 88 |
| LF 新增 / 丢失覆盖 | 26 / 0 | 8 / 0 |
| 聚合输出 | 913 → 939 | 80 → 88 |
| 新增 / 丢失输出 | 26 / 0 | 8 / 0 |
| 预测变化样本 | 28 | 9 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 2 | 1 |
| LF 冲突 | 4 → 5 | 1 → 2 |
| 概率变化样本 | 843 | 81 |
| 最大概率差的均值 | 0.028063 | 0.064653 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.83% | 71.67% |
| 全量 Macro-F1 | 79.04% | 82.81% |

验证集：修复 8 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_checkout_search_redirect | 11 | 3 |
| lf_channel_redirect_cue | 134 | 8 |
| lf_years_song_reflection_ham | 20 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 62ca0d4b73dc2239aa864eafea3cd30d64ac93d046a0bd9d3f44b0464f40fbf6 | 903c39396387d049a94e6c20bc9d3e6cda275ea54e22ae49a4cc9fdb38ef8f7b |
| results/lf_votes.csv | 4f24c9bd31fda24187d00120dbb63fbbe142b3288d3cf5517ea9e6bede5e6843 | 445ff76ecd6a5cc82c5dde102ebb3e3e5c85ae795a7d2534e4cf1b36fb4a791b |
| Snorkel/weak_labels.csv | a6ee158b3b4a295f3b4484bff82f17afcfb552c05e4a91e64a93c5b56d16b292 | 0ec637db67829c68394bd35bfb3fca74cabf8cd8a314fdd49613cd714a678e73 |

</details>
