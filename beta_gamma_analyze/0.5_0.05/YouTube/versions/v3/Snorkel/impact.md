# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 318 | 45 |
| LF 覆盖 | 864 → 1007 | 73 → 83 |
| LF 新增 / 丢失覆盖 | 143 / 0 | 10 / 0 |
| 聚合输出 | 864 → 1007 | 73 → 83 |
| 新增 / 丢失输出 | 143 / 0 | 10 / 0 |
| 预测变化样本 | 196 | 14 |
| 类别翻转 | 53 | 4 |
| 投票未变但聚合预测变化 | 51 | 1 |
| LF 冲突 | 1 → 21 | 1 → 4 |
| 概率变化样本 | 910 | 66 |
| 最大概率差的均值 | 0.047751 | 0.082678 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 61.67% |
| 全量 Macro-F1 | 71.28% | 71.87% |

验证集：修复 9 · 退化 4 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_short_nonpromo_reaction_ham | 162 | 33 |
| lf_comment_plea_spam | 33 | 7 |
| lf_nostalgia_timeframe_ham | 7 | 5 |
| lf_bare_short_link_spam | 121 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | 79e4cb52d69d3a3b2fea56fa35bf7f01e7f40cea120bb6eca33f04a610259ae0 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | ef99e3ddb59ef4d8a406dac572d54a88baecd43339f0e6c4af801845aba2aecf |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | cd6b78907750ffdb7e94560371027ce3789c458b3b5e8cffe09d9df4264f5cde |

</details>
