# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1108 | 103 |
| LF 覆盖 | 2934 → 3237 | 339 → 363 |
| LF 新增 / 丢失覆盖 | 303 / 0 | 24 / 0 |
| 聚合输出 | 2921 → 3227 | 338 → 362 |
| 新增 / 丢失输出 | 306 / 0 | 24 / 0 |
| 预测变化样本 | 306 | 24 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 30 → 35 | 3 → 3 |
| 概率变化样本 | 312 | 24 |
| 最大概率差的均值 | 0.033618 | 0.024000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.60% | 72.40% |
| 全量 Macro-F1 | 87.97% | 89.97% |

验证集：修复 24 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_question_informal_ham | 568 | 56 |
| lf_personal_narrative_firstperson_ham | 284 | 20 |
| lf_informal_net_polarity_ham | 333 | 34 |
| lf_plan_ready_time_ham | 84 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e0a247ff74a07dfdb95237b68cb213058b441d3c66567a1028050a39c6673082 | 1db843dac811d423fab6a5910d2dd9fbe8513c9aaddabad3becf40a5c17657a8 |
| results/lf_votes.csv | 68b014720c1b7ce3cf6799d51924278c1ba17471fe97ced761e02fb4d5166059 | 230f95e84545af19268ef4544226cf713b7a25f37663bf5ef59fd52295f09d96 |
| simple_vote/weak_labels.csv | 64f32e1e87cb77cc33d68b34c25112507a3595a17a0481c684f1574ccfe293ed | e4e7c82d9d89b9bbbfa21637a505cc9aa91b480e7fa07a2d0c7662927c018f6d |

</details>
