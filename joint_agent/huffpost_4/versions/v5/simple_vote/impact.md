# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1698 | 262 |
| LF 覆盖 | 7076 → 7324 | 1034 → 1069 |
| LF 新增 / 丢失覆盖 | 357 / 109 | 50 / 15 |
| 聚合输出 | 6765 → 7091 | 993 → 1041 |
| 新增 / 丢失输出 | 498 / 172 | 70 / 22 |
| 预测变化样本 | 678 | 93 |
| 类别翻转 | 8 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 576 → 480 | 75 → 63 |
| 概率变化样本 | 838 | 115 |
| 最大概率差的均值 | 0.036365 | 0.035436 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.67% | 50.35% |
| 全量 Macro-F1 | 61.89% | 64.48% |

验证集：修复 59 · 退化 9 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_platform_privacy | 351 | 59 |
| lf_scitech_research_history | 261 | 38 |
| lf_world_disaster_casualty | 323 | 48 |
| lf_business_work_economy | 653 | 101 |
| lf_business_consumer_market | 320 | 45 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 22e3a7827cb7502c078948071fc66ca9ea6bb1599b979604914cee77b0f45e78 | bb0043effae1cae1290a65363cf026945b95b9a63f20173a8844c092be85634f |
| results/lf_votes.csv | f502cdd274135d967b26d73fb0b4a4307f7dd0a69269ea01b364c77c8eedc96c | e2ef041c287e18675546090bf107a7972ad7f50e3c27c803d6b263c2bcdaf8a4 |
| simple_vote/weak_labels.csv | 6e8db4fa83b2fd4469dcd714230b90078f3c7087735250141487c23bf2708dda | 51b8b43ec265b3939f858ac88a43deea280932da08e2dca89fbe95cb7d498b94 |

</details>
