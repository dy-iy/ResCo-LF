# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 13800 | 1900 |
| LF 覆盖 | 13718 → 18868 | 1761 → 2488 |
| LF 新增 / 丢失覆盖 | 5983 / 833 | 813 / 86 |
| 聚合输出 | 13416 → 18319 | 1724 → 2417 |
| 新增 / 丢失输出 | 6051 / 1148 | 825 / 132 |
| 预测变化样本 | 7386 | 990 |
| 类别翻转 | 187 | 33 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 464 → 1038 | 60 → 132 |
| 概率变化样本 | 7761 | 1043 |
| 最大概率差的均值 | 0.126162 | 0.136887 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.97% | 57.92% |
| 全量 Macro-F1 | 55.26% | 70.52% |

验证集：修复 724 · 退化 80 · 新增误标 134


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_return | 67 | 11 |
| lf_pos_lexicon_weighted | 1735 | 220 |
| lf_neg_service_wait_lex | 4990 | 648 |
| lf_pos_short_strong_lex | 3134 | 443 |
| lf_neg_hype_value_pattern | 2269 | 264 |
| lf_neg_letdown_tail_lex | 1429 | 184 |
| lf_pos_exceed_expectation_pattern | 2851 | 494 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0c68d75c01834d9ae4e8919a57e840ddc636d8477487a397df6e211a30b39c77 | 9317aad7dee8e7117f639a3c074c9b794080285f407cd0c1fa9a4bf90c994d9a |
| results/lf_votes.csv | 7ca3365fa8e3e5b8ee2af04ed3deb09aaab9983370503e5516510b2cc9108b7f | bd051c8f44af3b9699e5fd206a056b42a0636e7378c0ba30d283412febc17def |
| simple_vote/weak_labels.csv | 7464746f6642513ea28e540c0d82aacdc490629a854c2f98aca02e266485717a | 43ad5f86b140745a4fec1bf4f7688f492f6f3b00f1b706a7281deb3e305f85ac |

</details>
