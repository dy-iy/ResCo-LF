# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 212 | 17 |
| LF 覆盖 | 864 → 913 | 73 → 80 |
| LF 新增 / 丢失覆盖 | 49 / 0 | 7 / 0 |
| 聚合输出 | 864 → 913 | 73 → 80 |
| 新增 / 丢失输出 | 49 / 0 | 7 / 0 |
| 预测变化样本 | 61 | 10 |
| 类别翻转 | 12 | 3 |
| 投票未变但聚合预测变化 | 9 | 2 |
| LF 冲突 | 1 → 4 | 1 → 1 |
| 概率变化样本 | 898 | 79 |
| 最大概率差的均值 | 0.049490 | 0.080132 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 65.83% |
| 全量 Macro-F1 | 71.28% | 79.04% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_checkout_imperative_promo | 181 | 12 |
| lf_engagement_begging_plea | 33 | 6 |
| lf_greeting_interjection_ham | 3 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | 62ca0d4b73dc2239aa864eafea3cd30d64ac93d046a0bd9d3f44b0464f40fbf6 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 4f24c9bd31fda24187d00120dbb63fbbe142b3288d3cf5517ea9e6bede5e6843 |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | a6ee158b3b4a295f3b4484bff82f17afcfb552c05e4a91e64a93c5b56d16b292 |

</details>
