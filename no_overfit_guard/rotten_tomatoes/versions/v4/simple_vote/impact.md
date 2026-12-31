# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 8526 | 1065 |
| 投票变化样本 | 1869 | 227 |
| LF 覆盖 | 3017 → 3638 | 371 → 458 |
| LF 新增 / 丢失覆盖 | 650 / 29 | 95 / 8 |
| 聚合输出 | 2968 → 3549 | 366 → 446 |
| 新增 / 丢失输出 | 667 / 86 | 93 / 13 |
| 预测变化样本 | 757 | 106 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 81 → 184 | 8 → 22 |
| 概率变化样本 | 814 | 111 |
| 最大概率差的均值 | 0.045101 | 0.049531 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.36% | 34.37% |
| 全量 Macro-F1 | 41.96% | 48.07% |

验证集：修复 70 · 退化 6 · 新增误标 23


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lb_negative_pan_net | 142 | 24 |
| lf_lb_pos_agreeable_net | 968 | 108 |
| lf_lb_neg_craft_deficit | 675 | 83 |
| lf_pat_neg_no_endorsement | 100 | 13 |
| lf_pat_pos_mild_endorsement | 119 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 94d9fe40520e574f839e2825227966229899c2f2235d84d635119b1b8b923cd8 | 04a83e359aa237b47a78a453c1d0cf0cee79c13cd8ad73a24a7f4bffb21943e0 |
| results/lf_votes.csv | c0786f5712ca61144c69dd514da72d5a2289e3488f18edff8b05a122b14442dc | 62595066ce08c515f1b8578b1b2a7c30b2f720d7cefdd1e2bdf537b6507345aa |
| simple_vote/weak_labels.csv | 590ec032f4c7bb307c2c15c593f8020336b15c107952ec1005022570a3f0a21f | 2bae7ca2a956131b64055f4c5fec16c95b174a26616c33bad65fa55db2bed9fc |

</details>
