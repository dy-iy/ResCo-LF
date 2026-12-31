# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 104 | 21 |
| LF 覆盖 | 691 → 716 | 97 → 107 |
| LF 新增 / 丢失覆盖 | 38 / 13 | 14 / 4 |
| 聚合输出 | 682 → 710 | 97 → 107 |
| 新增 / 丢失输出 | 42 / 14 | 14 / 4 |
| 预测变化样本 | 56 | 18 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 13 | 0 → 0 |
| 概率变化样本 | 56 | 18 |
| 最大概率差的均值 | 0.014811 | 0.034615 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.62% | 39.62% |
| 全量 Macro-F1 | 49.66% | 56.13% |

验证集：修复 14 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_reality_tv_banter | 15 | 4 |
| lf_new_sexist_female_aversion_refusal | 55 | 10 |
| lf_new_sexist_role_policing_v2 | 29 | 5 |
| lf_new_sexist_essentialist_role | 5 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2687919ae46ff9fdce1764071d7f693ec70db8f4ffb2a06ae9e8abce1936d470 | e703c99af1bbe822252bfcd6d742a08b299c350f6c74b075819e056236c84a0a |
| results/lf_votes.csv | d6f1268fea0fa2bd073437ce5b1bfa72fe943d4d29fc5c169935a117cdb5929e | 7ba4728eed45a83d39bc26602064e9ba5e73991b9d31130dbfa82911ab6b48b3 |
| simple_vote/weak_labels.csv | 57bd533d1be78d58fac727432f7b26de731eaada39f138b8c972e9663512c9ca | 2c25859df625d30c6c0e7eb876c55d877ea610e48fd3df659ee56132f09fd320 |

</details>
