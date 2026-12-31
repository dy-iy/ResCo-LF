# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3195 | 498 |
| LF 覆盖 | 11045 → 11214 | 1612 → 1627 |
| LF 新增 / 丢失覆盖 | 399 / 230 | 60 / 45 |
| 聚合输出 | 11045 → 11214 | 1612 → 1627 |
| 新增 / 丢失输出 | 399 / 230 | 60 / 45 |
| 预测变化样本 | 812 | 141 |
| 类别翻转 | 183 | 36 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 517 → 1453 | 75 → 211 |
| 概率变化样本 | 2558 | 394 |
| 最大概率差的均值 | 0.036753 | 0.043483 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.68% | 83.17% |
| 全量 Macro-F1 | 76.01% | 80.81% |

验证集：修复 56 · 退化 47 · 新增误标 40


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_experience_lexbal | 975 | 167 |
| lf_neg_negated_positive_pattern | 1488 | 212 |
| lf_neg_room_facility_condition_lexbal | 1040 | 156 |
| lf_neg_expectation_disappointment_lexbal | 319 | 50 |
| lf_neg_service_attitude_lexbal | 531 | 86 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 891646f29b88b8156d7b6e3b8f01dfb186027a60cd932219f94622ca9a35d60c | 64ccaac31ece0abe5f08b2edb7d07f900b39cc2f6bfa660ce3bb14dc494612b2 |
| results/lf_votes.csv | 98abd73b1096f6ec203730b060c511c97115e77f09f622fe1e56bc7399b10bd8 | ac4ac9981cb48ba71f43dab6dac58a1f87ca7b0b76cc7eb8f7cc373d62c2a420 |
| Snorkel/weak_labels.csv | 4ddb71647b8bdeaf6008caad7b12dc8d76dbe0ab1d193863b091ced5c949eee0 | 72ad85306e4749a064b75999bdfc25714bb5da62a667d12a8b562520861fd391 |

</details>
