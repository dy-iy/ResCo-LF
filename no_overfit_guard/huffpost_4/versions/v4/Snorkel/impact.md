# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 2501 | 367 |
| LF 覆盖 | 5312 → 6014 | 782 → 882 |
| LF 新增 / 丢失覆盖 | 702 / 0 | 100 / 0 |
| 聚合输出 | 5312 → 6014 | 782 → 882 |
| 新增 / 丢失输出 | 702 / 0 | 100 / 0 |
| 预测变化样本 | 771 | 111 |
| 类别翻转 | 69 | 11 |
| 投票未变但聚合预测变化 | 7 | 3 |
| LF 冲突 | 242 → 322 | 35 → 47 |
| 概率变化样本 | 6014 | 882 |
| 最大概率差的均值 | 0.102402 | 0.101559 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.84% | 42.67% |
| 全量 Macro-F1 | 53.10% | 57.51% |

验证集：修复 95 · 退化 5 · 新增误标 15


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
| Snorkel/metrics.json | 25e660fd91f30758df5f4abb2066bc4c2e910091c35404d6401a7a44450b2ac5 | 14237707e0b279afb57bc394c684913b0d7f019117d730233fa08f8ed0f28276 |
| results/lf_votes.csv | 726dc1f50be8dc91951f2cc10535bda5dc4936888a91b59d056625b7507a5383 | 9d34877d7a9d6fcb61002a336f7d800fb20e47fc91956ecd20386cf30c31c4b2 |
| Snorkel/weak_labels.csv | d371d055e2184b56a51a15859ba51f5feb10fa4cb70c71ec2c39125eb6c5b5fb | 160fd2981fc3b600d57dcfc82b15c66bbc7212db75610ad76e73c7f20964bd2a |

</details>
