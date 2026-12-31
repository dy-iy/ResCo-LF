# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 94 | 29 |
| LF 覆盖 | 744 → 791 | 93 → 100 |
| LF 新增 / 丢失覆盖 | 57 / 10 | 16 / 9 |
| 聚合输出 | 740 → 785 | 93 → 99 |
| 新增 / 丢失输出 | 58 / 13 | 16 / 10 |
| 预测变化样本 | 71 | 27 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 6 | 0 → 1 |
| 概率变化样本 | 71 | 27 |
| 最大概率差的均值 | 0.019473 | 0.053846 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.77% | 36.92% |
| 全量 Macro-F1 | 41.17% | 51.20% |

验证集：修复 17 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_disclaimer | 10 | 6 |
| lf_nonsexist_url_context | 3 | 4 |
| lf_nonsexist_women_positive | 11 | 5 |
| lf_sexist_gender_generalization | 54 | 11 |
| lf_nonsexist_like_a_man | 16 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 03f50545d9a72bef85de895826ea853442d5fcbfee2e30c97067ce4ff8c2a2be | 4b38ae9e05e7227e0220e43086efbc7894b1977057f7bf679c1ff123a48ece29 |
| results/lf_votes.csv | 5a60ad33739446cabb08da8e4b8a6d62a1a3a3c743264f508cecd62f077c0cb2 | 209295e9c5c13064d93cabf37e4ae0d5cf07599e914d49007588d65ae1265a46 |
| simple_vote/weak_labels.csv | 1b2ba2050a14d018a22d02d075f50b92d534664a58a22cb3fa0c5c4e4cdaff21 | 6fe1fe7ff07ef9cf2c6ceb57819ea2c3990631cf171360cb2534a34e23b36150 |

</details>
