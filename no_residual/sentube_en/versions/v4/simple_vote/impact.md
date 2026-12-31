# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11317 | 1602 |
| 投票变化样本 | 1431 | 175 |
| LF 覆盖 | 8317 → 8492 | 1249 → 1267 |
| LF 新增 / 丢失覆盖 | 175 / 0 | 18 / 0 |
| 聚合输出 | 8304 → 8480 | 1248 → 1267 |
| 新增 / 丢失输出 | 177 / 1 | 19 / 0 |
| 预测变化样本 | 179 | 19 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 50 → 52 | 3 → 3 |
| 概率变化样本 | 180 | 19 |
| 最大概率差的均值 | 0.007872 | 0.005722 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 77.90% | 79.09% |
| 全量 Macro-F1 | 89.51% | 89.89% |

验证集：修复 19 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_disagreement_correction | 511 | 91 |
| lf_tech_help_question | 475 | 35 |
| lf_conversational_mention_reply | 144 | 21 |
| lf_viewer_test_request | 477 | 41 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 49489c856a53a0a79dd686c929edd4c845bdc3cb2b1c24c8d6a65201da589079 | 5ae45d324efa6e5cd28a205a7102892ca10d170594831b27bf42dce64ca6fd6e |
| results/lf_votes.csv | a9e02f78c8942c715e6b7030d1bd2bf3ec188ca0dd577f6a9cb0abe122d6b141 | 74994a3ee83db5034b08b480cff17f9a3e5b575d621950b0d4cacc0910aceb6f |
| simple_vote/weak_labels.csv | 4e7370971593e598b6e3eec1c475c4ecebd00039591f2885e27d404ca7c327ef | fdd925730ba340609ce1eb25612e4bca0fba164d4c3df977e08b4d4763388f08 |

</details>
