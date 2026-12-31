# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 10101 | 1137 |
| LF 覆盖 | 46017 → 49994 | 5693 → 6195 |
| LF 新增 / 丢失覆盖 | 3977 / 0 | 502 / 0 |
| 聚合输出 | 46017 → 49994 | 5693 → 6195 |
| 新增 / 丢失输出 | 3977 / 0 | 502 / 0 |
| 预测变化样本 | 4258 | 542 |
| 类别翻转 | 281 | 40 |
| 投票未变但聚合预测变化 | 24 | 4 |
| LF 冲突 | 2159 → 2757 | 241 → 307 |
| 概率变化样本 | 47994 | 6013 |
| 最大概率差的均值 | 0.035977 | 0.033333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.02% | 46.74% |
| 全量 Macro-F1 | 58.22% | 61.63% |

验证集：修复 462 · 退化 15 · 新增误标 79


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
| Snorkel/metrics.json | 2466da948e2f83dbb91cba989352dd622c8b5bcbc363b805c5133f109903d31b | 3c80defd9e2a12eed35d5d7f6f5ffa471e1a14f5d088870ecd0e188879f19719 |
| results/lf_votes.csv | 36b390c8fd3e6bd1871bc099dac7e8d9c0429c25619eee1076b055eb1d6d5796 | 7199b234684e875956366461dae3c7ec56bc58b7532edf9bfd99b370610bd82d |
| Snorkel/weak_labels.csv | 0de5c84a1ce850c7e60feaab0ae0b0e4de847ca10f0e8401da08119e777d31ca | a824a6ac2630491d37bb7aa7b5ff5e7dab29969485949ef40361136c10725dfc |

</details>
