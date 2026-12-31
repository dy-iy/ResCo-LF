# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 10101 | 1137 |
| LF 覆盖 | 46017 → 49994 | 5693 → 6195 |
| LF 新增 / 丢失覆盖 | 3977 / 0 | 502 / 0 |
| 聚合输出 | 44668 → 48416 | 5538 → 6010 |
| 新增 / 丢失输出 | 4210 / 462 | 532 / 60 |
| 预测变化样本 | 4674 | 592 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2159 → 2757 | 241 → 307 |
| 概率变化样本 | 5095 | 628 |
| 最大概率差的均值 | 0.034288 | 0.034579 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.26% | 45.88% |
| 全量 Macro-F1 | 57.67% | 61.08% |

验证集：修复 464 · 退化 30 · 新增误标 68


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_disaster_casualties | 1707 | 193 |
| lf_scitech_gaming_network | 1840 | 272 |
| lf_business_macro_energy_cues | 3975 | 307 |
| lf_business_fda_regulatory | 775 | 115 |
| lf_business_deal_activity | 2052 | 273 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cfc999f91062ce05d4d24034d494c88ade46feca7003ee2d58d256eff21ac795 | 1eb433e536fe84ae7daeb194755594e11ff1a55cde8f8556644fc1245e79864d |
| results/lf_votes.csv | 36b390c8fd3e6bd1871bc099dac7e8d9c0429c25619eee1076b055eb1d6d5796 | 7199b234684e875956366461dae3c7ec56bc58b7532edf9bfd99b370610bd82d |
| simple_vote/weak_labels.csv | f2c5579a05525781d9e59c270fc02a4ea9caf27a010d0742e7c8bf79fc286b87 | 40b033d178617c9222b214442bd685a0241008482f9e4fb2619397966bacdb09 |

</details>
