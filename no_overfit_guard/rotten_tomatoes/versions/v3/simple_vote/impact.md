# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 616 | 90 |
| LF 覆盖 | 2845 → 3017 | 328 → 371 |
| LF 新增 / 丢失覆盖 | 207 / 35 | 50 / 7 |
| 聚合输出 | 2828 → 2968 | 325 → 366 |
| 新增 / 丢失输出 | 210 / 70 | 51 / 10 |
| 预测变化样本 | 285 | 61 |
| 类别翻转 | 5 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 24 → 81 | 4 → 8 |
| 概率变化样本 | 306 | 62 |
| 最大概率差的均值 | 0.017447 | 0.028638 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.32% | 28.36% |
| 全量 Macro-F1 | 36.94% | 41.96% |

验证集：修复 46 · 退化 3 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_worth_seeing | 1 | 1 |
| lf_lb_positive_praise_net | 80 | 12 |
| lf_pat_pos_affect_craft | 299 | 44 |
| lf_neg_deficit_explicit | 222 | 32 |
| lf_struct_concessive_negative_tail | 37 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cf6ebf329ef2e50b2b07d2fbe8c18f02aaf4dc5e8758d29c94d60b0d03c27e26 | 94d9fe40520e574f839e2825227966229899c2f2235d84d635119b1b8b923cd8 |
| results/lf_votes.csv | 92214d3a273722cd482982049674996101d3a5a5309cb988c8001af0002ac19e | c0786f5712ca61144c69dd514da72d5a2289e3488f18edff8b05a122b14442dc |
| simple_vote/weak_labels.csv | 324f0ee6d5ec7169e6a9faac3c82ce913d9aefc812ce20f5cbc8344b95bc5279 | 590ec032f4c7bb307c2c15c593f8020336b15c107952ec1005022570a3f0a21f |

</details>
