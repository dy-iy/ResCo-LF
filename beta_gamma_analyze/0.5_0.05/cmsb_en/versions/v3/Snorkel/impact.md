# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1823 | 260 |
| 投票变化样本 | 328 | 46 |
| LF 覆盖 | 466 → 703 | 57 → 90 |
| LF 新增 / 丢失覆盖 | 238 / 1 | 35 / 2 |
| 聚合输出 | 466 → 703 | 57 → 90 |
| 新增 / 丢失输出 | 238 / 1 | 35 / 2 |
| 预测变化样本 | 276 | 39 |
| 类别翻转 | 37 | 2 |
| 投票未变但聚合预测变化 | 22 | 2 |
| LF 冲突 | 5 → 16 | 0 → 0 |
| 概率变化样本 | 677 | 89 |
| 最大概率差的均值 | 0.060593 | 0.056728 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.23% | 30.38% |
| 全量 Macro-F1 | 30.09% | 43.72% |

验证集：修复 30 · 退化 1 · 新增误标 7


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
| Snorkel/metrics.json | 75718ababcdc91b4dc68d92c005eb1a706a51c33d9c02f85525696f7dcf5efe4 | 4b969e30d52c83453528d979ac2f3a634299afc1a04371092d44db6ef171c78f |
| results/lf_votes.csv | ffab4ef7b5e434db3a78ca3fd0804d0ac0b53dc7b5f7629f498918297a4f094a | 6e5b855832e8db85b8290fe52bfb6aa4a701ccb8db60195d92913930d9abb731 |
| Snorkel/weak_labels.csv | 40fd2b21f1cc0155a01158fe90b070cedaac18f0db74e62503d5fa8c927d9d92 | 9d8793cc48738ccd16682d55bcc135d2e074a0624a411cd69cda5ee89f902948 |

</details>
