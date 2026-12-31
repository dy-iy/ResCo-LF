# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 328 | 46 |
| LF 覆盖 | 466 → 703 | 57 → 90 |
| LF 新增 / 丢失覆盖 | 238 / 1 | 35 / 2 |
| 聚合输出 | 461 → 691 | 57 → 90 |
| 新增 / 丢失输出 | 242 / 12 | 35 / 2 |
| 预测变化样本 | 254 | 37 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 16 | 0 → 0 |
| 概率变化样本 | 254 | 37 |
| 最大概率差的均值 | 0.068934 | 0.071154 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 30.38% |
| 全量 Macro-F1 | 29.82% | 43.72% |

验证集：修复 29 · 退化 0 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_new_nonsexist_link_women_topic | 1 | 2 |
| lf_new_sexist_defensive_deflection | 181 | 22 |
| lf_new_nonsexist_reality_tv_banter | 117 | 16 |
| lf_new_nonsexist_antidiscrimination_lex | 14 | 3 |
| lf_new_sexist_prescriptive_roles | 18 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c189819e56a97290fbea46078713ebbc574c24a887542d216c5a51a89f2f12a | 32e876af0fd4d80449899fe4838bda117e86e5ef8b847a80344c7adbe3481429 |
| results/lf_votes.csv | ffab4ef7b5e434db3a78ca3fd0804d0ac0b53dc7b5f7629f498918297a4f094a | 6e5b855832e8db85b8290fe52bfb6aa4a701ccb8db60195d92913930d9abb731 |
| simple_vote/weak_labels.csv | cab85dca45170fab710e82367f692d41afabdf185c63ebe9fdb22784678b7bbc | 98a2e3586695c4c12d391a57923b0144a1e4fb77a143b08a64272f46d562b15f |

</details>
