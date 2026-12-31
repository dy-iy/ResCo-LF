# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 4163 | 488 |
| LF 覆盖 | 13212 → 13852 | 1635 → 1710 |
| LF 新增 / 丢失覆盖 | 674 / 34 | 78 / 3 |
| 聚合输出 | 12807 → 13340 | 1583 → 1647 |
| 新增 / 丢失输出 | 768 / 235 | 90 / 26 |
| 预测变化样本 | 1013 | 117 |
| 类别翻转 | 10 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1013 → 1389 | 122 → 164 |
| 概率变化样本 | 1380 | 159 |
| 最大概率差的均值 | 0.026418 | 0.023984 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.60% | 58.64% |
| 全量 Macro-F1 | 69.29% | 70.61% |

验证集：修复 71 · 退化 20 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_subtle_balance | 674 | 75 |
| lf_pos_fan_recommend | 1845 | 215 |
| lf_neg_only_good_concession | 195 | 26 |
| lf_pos_nostalgia_warmth | 1395 | 160 |
| lf_neg_wasted_potential_balance | 364 | 48 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2c537b3401cb3e60761f82da76f09ba01fdba38ccb9121676689d986daf86df7 | 40806cf1d25f99518feab956dc7a0b38b7428966770850f75489af388f8e3531 |
| results/lf_votes.csv | 98e75c8af8da22719b671a4dc81fe5a03c9a98cb92b38fd9a09fe16f5f4d447f | bab957c24ffd56c38d7224e13fca849af78f96bb004931dfdc0b27822f87dcaf |
| simple_vote/weak_labels.csv | 732c97aa6815a285d7d5f587388be5daf0174e6fbbc2d1ddb560674ece5286d3 | c55041dd236edee9f11d479e2c5ce45378e0c4277260481f617c30f59b615321 |

</details>
