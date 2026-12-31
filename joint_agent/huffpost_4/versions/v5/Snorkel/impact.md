# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1698 | 262 |
| LF 覆盖 | 7076 → 7324 | 1034 → 1069 |
| LF 新增 / 丢失覆盖 | 357 / 109 | 50 / 15 |
| 聚合输出 | 7076 → 7324 | 1034 → 1069 |
| 新增 / 丢失输出 | 357 / 109 | 50 / 15 |
| 预测变化样本 | 542 | 75 |
| 类别翻转 | 76 | 10 |
| 投票未变但聚合预测变化 | 21 | 3 |
| LF 冲突 | 576 → 480 | 75 → 63 |
| 概率变化样本 | 6633 | 961 |
| 最大概率差的均值 | 0.038331 | 0.039148 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 48.90% | 50.67% |
| 全量 Macro-F1 | 62.49% | 64.28% |

验证集：修复 43 · 退化 10 · 新增误标 16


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
| Snorkel/metrics.json | 14b297b78fb1e0596404e1de06fe07698cb7cf5aee282804f8c817dd82211ceb | fc547fd3f9a38b7eb472e043be4fc64b481ae2c76d337c5b752b31dd776f7d9d |
| results/lf_votes.csv | f502cdd274135d967b26d73fb0b4a4307f7dd0a69269ea01b364c77c8eedc96c | e2ef041c287e18675546090bf107a7972ad7f50e3c27c803d6b263c2bcdaf8a4 |
| Snorkel/weak_labels.csv | 97b9c4a495082a42b8893024a512db8a6f428020593ae3e71efa93a5a3c1de32 | 513b66d5bc14f7ce15822c9be618b3d2867b6bc0db348b4e804a6f64a36b2ece |

</details>
