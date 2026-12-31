# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 178 | 31 |
| LF 覆盖 | 703 → 691 | 90 → 97 |
| LF 新增 / 丢失覆盖 | 63 / 75 | 17 / 10 |
| 聚合输出 | 691 → 682 | 90 → 97 |
| 新增 / 丢失输出 | 69 / 78 | 17 / 10 |
| 预测变化样本 | 147 | 27 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 16 → 15 | 0 → 0 |
| 概率变化样本 | 149 | 27 |
| 最大概率差的均值 | 0.040684 | 0.051923 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.38% | 34.62% |
| 全量 Macro-F1 | 43.72% | 49.66% |

验证集：修复 17 · 退化 6 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_disclaimer | 13 | 4 |
| lf_new_sexist_defensive_deflection | 128 | 18 |
| lf_new_sexist_female_ability_neg | 22 | 6 |
| lf_new_sexist_woman_role_aversion | 20 | 5 |
| lf_new_nonsexist_woman_praise | 12 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 32e876af0fd4d80449899fe4838bda117e86e5ef8b847a80344c7adbe3481429 | 2687919ae46ff9fdce1764071d7f693ec70db8f4ffb2a06ae9e8abce1936d470 |
| results/lf_votes.csv | 6e5b855832e8db85b8290fe52bfb6aa4a701ccb8db60195d92913930d9abb731 | d6f1268fea0fa2bd073437ce5b1bfa72fe943d4d29fc5c169935a117cdb5929e |
| simple_vote/weak_labels.csv | 98a2e3586695c4c12d391a57923b0144a1e4fb77a143b08a64272f46d562b15f | 57bd533d1be78d58fac727432f7b26de731eaada39f138b8c972e9663512c9ca |

</details>
