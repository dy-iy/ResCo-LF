# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2501 | 367 |
| LF 覆盖 | 5312 → 6014 | 782 → 882 |
| LF 新增 / 丢失覆盖 | 702 / 0 | 100 / 0 |
| 聚合输出 | 5132 → 5841 | 762 → 860 |
| 新增 / 丢失输出 | 760 / 51 | 108 / 10 |
| 预测变化样本 | 811 | 118 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 242 → 322 | 35 → 47 |
| 概率变化样本 | 867 | 130 |
| 最大概率差的均值 | 0.043702 | 0.044722 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.36% | 42.19% |
| 全量 Macro-F1 | 52.83% | 57.30% |

验证集：修复 96 · 退化 6 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_athlete_highlight | 1042 | 151 |
| lf_world_country_governance | 342 | 53 |
| lf_scitech_science_discovery | 900 | 117 |
| lf_business_consumer_retail | 121 | 24 |
| lf_business_workplace_advice | 142 | 28 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | bf94350ab02986ba5dd504f89fa365eb906631e56b4b057d4893ba0cccce219e | 212bd1cd8e4869caa28429096a7b727a29603d2d9b7a4aa8fa4e1cfe6bd29c26 |
| results/lf_votes.csv | 726dc1f50be8dc91951f2cc10535bda5dc4936888a91b59d056625b7507a5383 | 9d34877d7a9d6fcb61002a336f7d800fb20e47fc91956ecd20386cf30c31c4b2 |
| simple_vote/weak_labels.csv | c44eefef28d2016b02efd973d5bea6809e758aeae2f8c60fd6c428be79d666b1 | 77b0c1c6e684e82d4167fdad2f1114059c5549df4dfebd6189ce0b90c9b661c4 |

</details>
