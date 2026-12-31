# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 12815 | 1830 |
| 投票变化样本 | 3195 | 498 |
| LF 覆盖 | 11045 → 11214 | 1612 → 1627 |
| LF 新增 / 丢失覆盖 | 399 / 230 | 60 / 45 |
| 聚合输出 | 10846 → 10766 | 1582 → 1558 |
| 新增 / 丢失输出 | 550 / 630 | 84 / 108 |
| 预测变化样本 | 1405 | 215 |
| 类别翻转 | 225 | 23 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 517 → 1453 | 75 → 211 |
| 概率变化样本 | 2149 | 329 |
| 最大概率差的均值 | 0.073310 | 0.079158 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.30% | 80.87% |
| 全量 Macro-F1 | 77.38% | 81.91% |

验证集：修复 67 · 退化 93 · 新增误标 40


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
| simple_vote/metrics.json | 6493e00d1850c1d05fe7d3e36ee4dd3ffa2915dc99f626e219b3f8d703c220af | 0076f353dff3e29fb5e94ad0dfd5b1756c04cddaa89ef3a211c39c30ceb3419a |
| results/lf_votes.csv | 98abd73b1096f6ec203730b060c511c97115e77f09f622fe1e56bc7399b10bd8 | ac4ac9981cb48ba71f43dab6dac58a1f87ca7b0b76cc7eb8f7cc373d62c2a420 |
| simple_vote/weak_labels.csv | 06a4348158efe17a7ab63aa36d928fac3807a972b619950ce4b9219919c06eeb | fd2808247a3a46d95bbc101d7bbb2434167ed847ca1f192ea1850b2590689fd1 |

</details>
