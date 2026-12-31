# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 1166 | 172 |
| LF 覆盖 | 10723 → 10763 | 1574 → 1581 |
| LF 新增 / 丢失覆盖 | 182 / 142 | 27 / 20 |
| 聚合输出 | 10361 → 10466 | 1521 → 1545 |
| 新增 / 丢失输出 | 302 / 197 | 45 / 21 |
| 预测变化样本 | 510 | 72 |
| 类别翻转 | 11 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 483 → 415 | 74 → 57 |
| 概率变化样本 | 564 | 83 |
| 最大概率差的均值 | 0.020544 | 0.022067 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.78% | 81.58% |
| 全量 Macro-F1 | 75.16% | 79.83% |

验证集：修复 45 · 退化 12 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_overall_lexicon | 204 | 28 |
| lf_neg_value_service_phrase | 158 | 28 |
| lf_neg_experience_net_lexicon | 614 | 91 |
| lf_neg_tail_verdict_balance | 509 | 78 |
| lf_neg_service_management_lexicon | 251 | 33 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 49f2169e6c86f0cc5ec19627af801725ef8b681b75961e860475316f46755e4f | 78cb8c39b5b94ed2ddb2a43110604eea05fef907b6aae0738d0dc00cffc6702f |
| results/lf_votes.csv | 7e77eeea85af1001f146e406b92fcf439bdfe21c54c436c761d05cfbbbfaffe8 | 667e465a70cdf3fdf6bfc2f0c793999f9d90b245a7d157e47926afd3f276f0b7 |
| simple_vote/weak_labels.csv | 9fb56cd6cc8e3a000604d25c833fa97a965c38f073c03fa411ebf8832b49f921 | 57bf2ede0a055fe466120119fc30e8f8d10b2918214054d2f82b8f463f0e63f8 |

</details>
