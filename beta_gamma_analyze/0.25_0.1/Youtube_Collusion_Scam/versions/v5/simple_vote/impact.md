# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 617 | 180 |
| LF 覆盖 | 620 → 829 | 221 → 253 |
| LF 新增 / 丢失覆盖 | 212 / 3 | 32 / 0 |
| 聚合输出 | 614 → 825 | 220 → 251 |
| 新增 / 丢失输出 | 217 / 6 | 33 / 2 |
| 预测变化样本 | 224 | 35 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 16 → 12 | 9 → 6 |
| 概率变化样本 | 238 | 43 |
| 最大概率差的均值 | 0.091203 | 0.060714 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.45% | 79.22% |
| 全量 Macro-F1 | 82.71% | 87.77% |

验证集：修复 28 · 退化 1 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_structural_fan_thread_no_promo | 40 | 17 |
| lf_structural_qa_support_no_enticement | 198 | 44 |
| lf_lexicon_mentorship_gain_pitch | 287 | 92 |
| lf_lexicon_market_correction_chat | 218 | 62 |
| lf_pattern_price_target_chatter | 59 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1405fe8fdee2fece5897c6c2ba03cb6075f83565a47b34262f24a2ec25b0caef | bc143790fe49b0ad384ab8c10f4879ef0c18aa87a824c4541264f95e221a801c |
| results/lf_votes.csv | b1e5c823eccc750fc2d59ca087347655a0f463adcd027e101a94569d08333f05 | dce398881c39f9d537ec90444c1606259216a0b0df4b84417db2e041fa4981c7 |
| simple_vote/weak_labels.csv | 766929b7ef5fcabe27a44ce54b6379382e3040caf81e5907cbb1495364c8632d | 7e7e5cf1aaed9d2d54d4539e82dd9e86d27fd2f55f381d4837550ec33a5cc926 |

</details>
