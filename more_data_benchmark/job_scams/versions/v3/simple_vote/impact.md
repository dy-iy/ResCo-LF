# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 11318 | 1424 |
| 投票变化样本 | 6848 | 845 |
| LF 覆盖 | 1364 → 7238 | 201 → 917 |
| LF 新增 / 丢失覆盖 | 5893 / 19 | 718 / 2 |
| 聚合输出 | 1361 → 7139 | 201 → 904 |
| 新增 / 丢失输出 | 5891 / 113 | 716 / 13 |
| 预测变化样本 | 6034 | 734 |
| 类别翻转 | 30 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 129 | 0 → 16 |
| 概率变化样本 | 6035 | 734 |
| 最大概率差的均值 | 0.267060 | 0.258778 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.11% | 58.71% |
| 全量 Macro-F1 | 20.08% | 50.24% |

验证集：修复 693 · 退化 1 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scam_pitch_balance | 40 | 9 |
| lf_scam_vacancy_apply_pattern | 15 | 3 |
| lf_prof_role_lexicon | 6715 | 829 |
| lf_professional_requirement_balance | 980 | 119 |
| lf_posting_sections_structural | 712 | 89 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 504152b77642fc07b937d4be72333f49286ae7c43ca3ae35065b49858b9ccf8c | 4fbdfd921ece41935fb849ed8aa14da5fefd019262c21fc15f5f8fbab0fe45c9 |
| results/lf_votes.csv | d7874f5ddb2336685b978c20d255bd2e27bcd0e2c9212761ec13f0a69b7239a0 | f74e95ab958b44f291ef526519c7a68a5fca146b6c6e0755d4dbde772ba215f3 |
| simple_vote/weak_labels.csv | 540188799154140593132c44de9fdce9ec456431e1830ccd41fd6ebff19f2b63 | 2846abf82066101ed0e82c6aad53e858a182a4c327c6a0a16f5c45fcb7ff1881 |

</details>
