# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 617 | 180 |
| LF 覆盖 | 620 → 829 | 221 → 253 |
| LF 新增 / 丢失覆盖 | 212 / 3 | 32 / 0 |
| 聚合输出 | 620 → 829 | 221 → 253 |
| 新增 / 丢失输出 | 212 / 3 | 32 / 0 |
| 预测变化样本 | 216 | 33 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 16 → 12 | 9 → 6 |
| 概率变化样本 | 558 | 159 |
| 最大概率差的均值 | 0.084242 | 0.066959 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.78% | 79.87% |
| 全量 Macro-F1 | 82.93% | 88.20% |

验证集：修复 28 · 退化 0 · 新增误标 5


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
| Snorkel/metrics.json | 37bd71857baaaf3a2754feb33bb1097b0c6686c221ba6d7860724ffec102f501 | df7c37d1d4c35c56580396accd25902855eb509ebbdb434e4cd7f476a946aa37 |
| results/lf_votes.csv | b1e5c823eccc750fc2d59ca087347655a0f463adcd027e101a94569d08333f05 | dce398881c39f9d537ec90444c1606259216a0b0df4b84417db2e041fa4981c7 |
| Snorkel/weak_labels.csv | 3972e1a770b7d49a7faf590e2757b2776690c3ea1f265f31289386ea39c2f85a | 612d9aa7f479f4039b3eff47afe85a09b926658939937688369cbbbabfc7b4a0 |

</details>
