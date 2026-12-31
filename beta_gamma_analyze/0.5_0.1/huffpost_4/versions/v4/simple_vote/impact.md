# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 13037 | 1863 |
| 投票变化样本 | 1683 | 239 |
| LF 覆盖 | 5140 → 5716 | 749 → 826 |
| LF 新增 / 丢失覆盖 | 581 / 5 | 78 / 1 |
| 聚合输出 | 5011 → 5568 | 724 → 801 |
| 新增 / 丢失输出 | 619 / 62 | 83 / 6 |
| 预测变化样本 | 681 | 89 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 189 → 245 | 34 → 39 |
| 概率变化样本 | 710 | 97 |
| 最大概率差的均值 | 0.036697 | 0.034380 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 35.64% | 39.56% |
| 全量 Macro-F1 | 50.17% | 54.20% |

验证集：修复 75 · 退化 2 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_authority_pattern | 18 | 5 |
| lf_business_money_market_lex | 989 | 144 |
| lf_world_geo_governance_lex | 217 | 34 |
| lf_sci_study_discovery_lex | 293 | 40 |
| lf_business_career_selfhelp_lex | 254 | 34 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 70355d37684c335a2fd8193362dfdfce03cc501229c79854c236c6016a0a3d66 | d01f363a69f0ff41f8bc0146bcaf45c867f8ae2a746df47801765ba0f380979b |
| results/lf_votes.csv | be26fc6b0704e57f8f57a3371267cc48cf6188466f156583ccbc8e14038ccc50 | 8b31fad6f2c7feee179e4e113c18c1e0907916cf478c67952e7676ffb69cf9ef |
| simple_vote/weak_labels.csv | bdea18a8b86c1c5da812fbc4def18087ad5d00f8232d5182734f168891d94c77 | f68b5f329a13c4033d173b12c92ca30e9bfcc5aab556557fd7e2d629d929d0e2 |

</details>
