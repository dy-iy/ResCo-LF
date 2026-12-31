# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 10581 | 1380 |
| LF 覆盖 | 30003 → 35852 | 3402 → 4170 |
| LF 新增 / 丢失覆盖 | 6236 / 387 | 850 / 82 |
| 聚合输出 | 29241 → 34655 | 3324 → 4038 |
| 新增 / 丢失输出 | 6563 / 1149 | 881 / 167 |
| 预测变化样本 | 7811 | 1057 |
| 类别翻转 | 99 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 779 → 1536 | 82 → 159 |
| 概率变化样本 | 7854 | 1064 |
| 最大概率差的均值 | 0.057548 | 0.063347 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.07% | 30.02% |
| 全量 Macro-F1 | 36.70% | 44.65% |

验证集：修复 763 · 退化 49 · 新增误标 127


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 525 | 106 |
| lf_business_fx_commodities | 2889 | 369 |
| lf_world_mideast_nuclear | 2398 | 360 |
| lf_sports_cricket_terms | 451 | 135 |
| lf_business_corporate_action | 4282 | 410 |
| lf_business_reuters_ticker | 1264 | 86 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 751e3cc55dd51d3f23c4dec53bac8f1bdf05f6ae21f3ec17c2fff665905e5606 | ffa117eaff0ef9f7216309abddb40dc1e6ec25bc45cac8e13a6ae470a580fe49 |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | c969ce23f62beda297474c41bf0a75d803441b6ff65e3ac64b9e3f23aa5a0bba |
| simple_vote/weak_labels.csv | 4e83f4e38a225f341dd0dcaf594bdb000da387691e054fe83349b420723642b6 | d7c0601f8831570f9bdb64b7ea6a10013d8ae9306ddffdb224a121554ab0f336 |

</details>
