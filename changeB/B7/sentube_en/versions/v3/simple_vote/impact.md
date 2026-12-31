# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1813 | 282 |
| LF 覆盖 | 3866 → 5023 | 549 → 733 |
| LF 新增 / 丢失覆盖 | 1159 / 2 | 185 / 1 |
| 聚合输出 | 3862 → 5016 | 548 → 733 |
| 新增 / 丢失输出 | 1159 / 5 | 186 / 1 |
| 预测变化样本 | 1166 | 187 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 9 | 1 → 0 |
| 概率变化样本 | 1166 | 187 |
| 最大概率差的均值 | 0.051574 | 0.058365 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.14% | 45.76% |
| 全量 Macro-F1 | 63.98% | 74.94% |

验证集：修复 186 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | b124fb8ccef91326f3284ed2a55bb174bebca91c406fe65103766b12251d2404 | 91aeb3cdbb8a00a3e97fa8c08bf705bfadad5f0efc6dafbac478222291272119 |
| results/lf_votes.csv | ba24041edb042241ef01af6911b2d9e431512542c4eae5605042c3f1a75d7727 | 4a6e873709415f735e114545ebffa8c028da8a1110de9cec9bf7eb30d7211728 |
| simple_vote/weak_labels.csv | 59f913e192c4b5f0b6f198eebd4058342cdb850494f236249db75a6043cbfbec | 962d6e033c352cdb3dc0ef6c51192b21640c0c5fea65c5e5be0e0c1de7fd9a71 |

</details>
