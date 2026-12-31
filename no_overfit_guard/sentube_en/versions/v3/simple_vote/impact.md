# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 2946 | 379 |
| LF 覆盖 | 1759 → 3913 | 262 → 555 |
| LF 新增 / 丢失覆盖 | 2154 / 0 | 293 / 0 |
| 聚合输出 | 1749 → 3894 | 260 → 554 |
| 新增 / 丢失输出 | 2156 / 11 | 294 / 0 |
| 预测变化样本 | 2168 | 294 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 39 → 59 | 3 → 4 |
| 概率变化样本 | 2201 | 296 |
| 最大概率差的均值 | 0.096055 | 0.091844 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.17% | 34.46% |
| 全量 Macro-F1 | 49.80% | 65.23% |

验证集：修复 293 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_vehicle_opinion_thread | 652 | 150 |
| lf_search_money_scheme | 74 | 5 |
| lf_free_device_testimonial | 123 | 8 |
| lf_first_person_product_balance | 1998 | 220 |
| lf_laughter_conversational | 854 | 129 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5db6c4e2269b32b7be707ada8d7f15615c304cc033924cc16ada0c86d426f2a8 | 222e8172e57b89703f30d90f268b6dfd183a465909d932c3ebf2a404d148974c |
| results/lf_votes.csv | 678099bbfc2ea0854520ebb084648c848dcad01ba0a4e7ff212044d3c3f8ae8b | ec7aba550d1e3c146e1d5dae204ba306afa65b593b3f201e663eed25d0b72293 |
| simple_vote/weak_labels.csv | abd839892ae33e4ee386bd608dcc5d1b0f312817b9fbab98f9df62ea145855bb | e9338f091ff4c223162fcb6fe04115cd77e549873d984ba961a7d98028a5b05b |

</details>
